from flask import Flask, render_template, jsonify
import pandas as pd
import json

app = Flask(__name__)

# Carrega os dados
df = pd.read_csv('dados/simulacao_precos_combustiveis_brasil.csv')

# Normaliza os nomes das colunas
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/resumo')
def resumo():
    resumo = {
        'total_registros': int(len(df)),
        'preco_medio': round(float(df['preco'].mean()), 2),
        'preco_max': round(float(df['preco'].max()), 2),
        'preco_min': round(float(df['preco'].min()), 2),
    }
    return jsonify(resumo)

@app.route('/api/preco_por_combustivel')
def preco_por_combustivel():
    dados = df.groupby('tipo_combustivel')['preco'].mean().round(2).reset_index()
    return jsonify(dados.to_dict(orient='records'))

@app.route('/api/preco_por_estado')
def preco_por_estado():
    dados = df.groupby('estado')['preco'].mean().round(2).reset_index()
    dados = dados.sort_values('preco', ascending=False)
    return jsonify(dados.to_dict(orient='records'))

@app.route('/api/evolucao_temporal')
def evolucao_temporal():
    df['data'] = pd.to_datetime(df['data'])
    dados = df.groupby('data')['preco'].mean().round(2).reset_index()
    dados['data'] = dados['data'].dt.strftime('%Y-%m-%d')
    return jsonify(dados.to_dict(orient='records'))

@app.route('/api/tabela')
def tabela():
    dados = df.head(100).to_dict(orient='records')
    return jsonify(dados)

if __name__ == '__main__':
    app.run(debug=True)

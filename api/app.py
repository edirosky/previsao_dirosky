from flask import Flask, jsonify, request
from flask_cors import CORS
import os
from datetime import datetime
import json

app = Flask(__name__)
CORS(app)  # Permitir requisições do Streamlit

# Simulação de dados (substituir por banco real depois)
jogos = []

@app.route('/')
def home():
    return "API Previsao Dirosky - Backend Ativo"

@app.route('/api/health')
def health():
    return jsonify({
        "status": "online",
        "timestamp": datetime.now().isoformat(),
        "service": "previsao_dirosky_api"
    })

@app.route('/api/jogos', methods=['GET'])
def get_jogos():
    """Retorna lista de jogos com previsões"""
    try:
        # Aqui virá consulta ao banco de dados
        return jsonify({
            "success": True,
            "count": len(jogos),
            "jogos": jogos,
            "last_update": datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/coletar', methods=['POST'])
def coletar_dados():
    """Endpoint para coleta de dados (protegido)"""
    # Verificar chave de API
    api_key = request.headers.get('X-API-Key')
    expected_key = os.environ.get('COLLECTOR_API_KEY')
    
    if not api_key or api_key != expected_key:
        return jsonify({"error": "Unauthorized"}), 401
    
    try:
        # Chamar função de coleta
        from utils.coletor import coletar_previsoes
        resultado = coletar_previsoes()
        
        return jsonify({
            "success": True,
            "message": "Coleta realizada",
            "result": resultado
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/previsao/<jogo_id>', methods=['GET'])
def get_previsao(jogo_id):
    """Retorna previsões específicas de um jogo"""
    # Implementar busca por ID
    return jsonify({
        "jogo_id": jogo_id,
        "previsoes": [
            {"modelo": "ensemble_1", "probabilidade": 0.65},
            {"modelo": "ensemble_2", "probabilidade": 0.72},
            {"modelo": "ensemble_3", "probabilidade": 0.58}
        ]
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)

import requests
import json

# Configuração
BASE_URL = "http://localhost:8000"

# ID do thread existente (substitua pelo ID real de um thread existente)
THREAD_ID = "test-page-id"  # Substitua pelo external_page_id de um thread existente

# Dados do comentário (formato correto conforme CommentCreate)
comment_data = {
    "thread_id": THREAD_ID,
    "author_name": "Teste Direto",
    "author_email": "teste@example.com",
    "content": "Este é um comentário de teste direto.",
    "parent_id": None
}

print(f"Enviando dados para criação de comentário: {json.dumps(comment_data, indent=2)}")

# Enviando requisição para criar comentário
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/comments/",
        json=comment_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"SUCESSO! Comentário enviado para moderação: {result['comment_id']}")
    else:
        print(f"ERRO! Falha na criação do comentário: {response.text}")
        
except Exception as e:
    print(f"ERRO! Exceção: {str(e)}")
import requests
import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()

# Configurações do NoCodeBackend
NOCODEBACKEND_BASE_URL = os.getenv("NOCODEBACKEND_BASE_URL", "https://openapi.nocodebackend.com")
NOCODEBACKEND_API_KEY = os.getenv("NOCODEBACKEND_API_KEY")
NOCODEBACKEND_INSTANCE = os.getenv("NOCODEBACKEND_INSTANCE")

print("=== TESTE SIMPLIFICADO DE CRIAÇÃO DE COMENTÁRIOS ===")
print(f"NoCodeBackend URL: {NOCODEBACKEND_BASE_URL}")
print(f"NoCodeBackend Instance: {NOCODEBACKEND_INSTANCE}")

# Dados para criação de comentário
comment_data = {
    "thread_referencia_id": 1,  # ID numérico de um thread existente
    "parent_referencia_id": None,
    "author_name": "Teste Simples",
    "author_email": "teste@example.com",
    "content": "Este é um comentário de teste simples.",
    "is_approved": 0
}

# Teste direto no NoCodeBackend
try:
    response = requests.post(
        f"{NOCODEBACKEND_BASE_URL}/create/comments",
        json=comment_data,
        headers={
            "Content-Type": "application/json",
            "Authorization": NOCODEBACKEND_API_KEY,
            "Instance": NOCODEBACKEND_INSTANCE
        }
    )
    
    print(f"Status: {response.status_code}")
    print(f"Resposta: {response.text}")
    
    if response.status_code == 200:
        print("✅ SUCESSO na criação do comentário!")
    else:
        print("❌ FALHA na criação do comentário!")
except Exception as e:
    print(f"❌ ERRO: {str(e)}")

print("=== FIM DO TESTE ===")
import requests
import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()

# Configurações do NoCodeBackend
NOCODEBACKEND_BASE_URL = os.getenv("NOCODEBACKEND_BASE_URL", "https://openapi.nocodebackend.com")
NOCODEBACKEND_API_KEY = os.getenv("NOCODEBACKEND_API_KEY")
NOCODEBACKEND_INSTANCE = os.getenv("NOCODEBACKEND_INSTANCE")

print(f"API Key: {NOCODEBACKEND_API_KEY}")
print(f"Instance: {NOCODEBACKEND_INSTANCE}")

# Dados para criação de comentário
comment_data = {
    "thread_referencia_id": 1,
    "parent_referencia_id": None,
    "author_name": "Teste Final",
    "author_email_hash": "hash-teste",
    "content": "Este é um comentário de teste final.",
    "is_approved": 0
}

# URL com o parâmetro Instance na query string
url = f"{NOCODEBACKEND_BASE_URL}/create/comments?Instance={NOCODEBACKEND_INSTANCE}"

# Teste direto no NoCodeBackend
try:
    # Tentativa 1: Authorization como Bearer token
    headers1 = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {NOCODEBACKEND_API_KEY}"
    }
    print("\nTentativa 1: Authorization como Bearer token")
    response1 = requests.post(url, json=comment_data, headers=headers1)
    print(f"Status: {response1.status_code}")
    print(f"Resposta: {response1.text}")

    # Tentativa 2: Authorization como valor direto
    headers2 = {
        "Content-Type": "application/json",
        "Authorization": NOCODEBACKEND_API_KEY
    }
    print("\nTentativa 2: Authorization como valor direto")
    response2 = requests.post(url, json=comment_data, headers=headers2)
    print(f"Status: {response2.status_code}")
    print(f"Resposta: {response2.text}")

    # Tentativa 3: Instance como header e Authorization como Bearer
    headers3 = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {NOCODEBACKEND_API_KEY}",
        "Instance": NOCODEBACKEND_INSTANCE
    }
    url3 = f"{NOCODEBACKEND_BASE_URL}/create/comments"
    print("\nTentativa 3: Instance como header e Authorization como Bearer")
    response3 = requests.post(url3, json=comment_data, headers=headers3)
    print(f"Status: {response3.status_code}")
    print(f"Resposta: {response3.text}")

    # Tentativa 4: Instance como header e Authorization como valor direto
    headers4 = {
        "Content-Type": "application/json",
        "Authorization": NOCODEBACKEND_API_KEY,
        "Instance": NOCODEBACKEND_INSTANCE
    }
    url4 = f"{NOCODEBACKEND_BASE_URL}/create/comments"
    print("\nTentativa 4: Instance como header e Authorization como valor direto")
    response4 = requests.post(url4, json=comment_data, headers=headers4)
    print(f"Status: {response4.status_code}")
    print(f"Resposta: {response4.text}")

except Exception as e:
    print(f"❌ ERRO: {str(e)}")

print("\n=== FIM DO TESTE ===")
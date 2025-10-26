import requests
import os
import json
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()

# Configurações do NoCodeBackend
NOCODEBACKEND_BASE_URL = os.getenv("NOCODEBACKEND_BASE_URL", "https://openapi.nocodebackend.com")
NOCODEBACKEND_API_KEY = os.getenv("NOCODEBACKEND_API_KEY")
NOCODEBACKEND_INSTANCE = os.getenv("NOCODEBACKEND_INSTANCE")

# Configurações do FastAPI
FASTAPI_BASE_URL = "http://localhost:8000"

print("=== TESTE DE CRIAÇÃO DE COMENTÁRIOS ===")
print(f"NoCodeBackend URL: {NOCODEBACKEND_BASE_URL}")
print(f"NoCodeBackend Instance: {NOCODEBACKEND_INSTANCE}")

# Primeiro, vamos listar os threads existentes para usar um ID válido
print("\n0. BUSCANDO THREADS EXISTENTES")
try:
    response = requests.get(
        f"{FASTAPI_BASE_URL}/api/v1/threads/",
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        threads = response.json()
        print(f"Threads encontrados: {json.dumps(threads, indent=2)}")
        if threads and len(threads) > 0:
            thread_id = threads[0].get("external_page_id")
            print(f"Usando thread_id: {thread_id}")
        else:
            thread_id = "test-final-api"  # Valor padrão caso não encontre threads
    else:
        thread_id = "test-final-api"  # Valor padrão caso a API não responda
        print(f"Erro ao buscar threads: {response.status_code} - {response.text}")
except Exception as e:
    thread_id = "test-final-api"  # Valor padrão caso ocorra erro
    print(f"Erro ao buscar threads: {str(e)}")

# 1. Teste direto na API do FastAPI
print("\n1. TESTE NA API FASTAPI")

# Dados corretos para a API FastAPI
fastapi_payload = {
    "thread_id": thread_id,
    "author_name": "Teste FastAPI",
    "author_email": "teste@example.com",
    "content": "Este é um comentário de teste via FastAPI.",
    "parent_id": None
}

print(f"Enviando para FastAPI: {json.dumps(fastapi_payload, indent=2)}")

try:
    response = requests.post(
        f"{FASTAPI_BASE_URL}/api/v1/comments/",
        json=fastapi_payload,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Resposta: {response.text}")
    
    if response.status_code == 200:
        print("✅ SUCESSO no teste FastAPI!")
    else:
        print("❌ FALHA no teste FastAPI!")
except Exception as e:
    print(f"❌ ERRO: {str(e)}")

# 2. Teste direto no NoCodeBackend
print("\n2. TESTE DIRETO NO NOCODEBACKEND")

# Dados corretos para o NoCodeBackend
nocodebackend_payload = {
    "thread_referencia_id": 1,  # Substitua pelo ID numérico de um thread existente
    "parent_referencia_id": None,
    "author_name": "Teste NoCodeBackend",
    "author_email": "teste@example.com",
    "content": "Este é um comentário de teste direto no NoCodeBackend.",
    "is_approved": 0
}

print(f"Enviando para NoCodeBackend: {json.dumps(nocodebackend_payload, indent=2)}")

try:
    response = requests.post(
        f"{NOCODEBACKEND_BASE_URL}/create/comments",
        json=nocodebackend_payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {NOCODEBACKEND_API_KEY}",
            "Instance": NOCODEBACKEND_INSTANCE
        }
    )
    
    print(f"Status: {response.status_code}")
    print(f"Resposta: {response.text}")
    
    if response.status_code == 200:
        print("✅ SUCESSO no teste NoCodeBackend!")
    else:
        print("❌ FALHA no teste NoCodeBackend!")
except Exception as e:
    print(f"❌ ERRO: {str(e)}")

print("\n=== FIM DOS TESTES ===")
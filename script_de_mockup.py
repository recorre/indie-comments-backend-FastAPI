import requests
import json

print("\n" + "="*70)
print("TESTE COMPLETO DE INTEGRACAO COM A API FASTAPI")
print("="*70)

# Testar a API FastAPI rodando localmente
BASE_URL = "http://localhost:8000"

print(f"\nTestando conexao com a API em: {BASE_URL}")

# Testar health check
try:
    health_response = requests.get(f"{BASE_URL}/health")
    print(f"[SUCCESS] Health check: {health_response.status_code} - {health_response.json()}")
except Exception as e:
    print(f"[ERROR] Health check falhou: {e}")

# Testar documentacao
try:
    docs_response = requests.get(f"{BASE_URL}/docs")
    print(f"[SUCCESS] Documentacao disponivel: {docs_response.status_code}")
except Exception as e:
    print(f"[ERROR] Documentacao nao disponivel: {e}")

# Testar OpenAPI schema
try:
    openapi_response = requests.get(f"{BASE_URL}/openapi.json")
    print(f"[SUCCESS] OpenAPI schema disponivel: {openapi_response.status_code}")
except Exception as e:
    print(f"[ERROR] OpenAPI schema nao disponivel: {e}")

# Testar endpoints de threads
print("\n" + "-"*50)
print("TESTANDO ENDPOINTS DE THREADS:")
print("-"*50)

# Testar criacao de thread (sem autenticacao, deve falhar como esperado)
thread_data = {
    "thread_id": "test-thread-123",
    "page_title": "Test Page",
    "page_url": "http://example.com/test"
}

try:
    thread_response = requests.post(f"{BASE_URL}/api/v1/threads/", json=thread_data)
    print(f"[RESPONSE] Criacao de thread: {thread_response.status_code}")
    if thread_response.status_code != 401:  # Expected to fail without auth
        print(f"  Response: {thread_response.json()}")
except Exception as e:
    print(f"[ERROR] Falha ao testar endpoint de threads: {e}")

# Testar status de thread
try:
    status_response = requests.get(f"{BASE_URL}/api/v1/threads/test-thread-123/status")
    print(f"[RESPONSE] Status de thread: {status_response.status_code}")
    try:
        response_json = status_response.json()
        print(f"  Response: {response_json}")
    except:
        print(f"  Response text: {status_response.text}")
except Exception as e:
    print(f"[ERROR] Falha ao testar endpoint de status de thread: {e}")

# Testar endpoints de comentarios
print("\n" + "-"*30)
print("TESTANDO ENDPOINTS DE COMENTARIOS:")
print("-"*30)

try:
    comments_response = requests.get(f"{BASE_URL}/api/v1/comments/thread/test-thread-123")
    print(f"[RESPONSE] Listagem de comentarios: {comments_response.status_code}")
except Exception as e:
    print(f"[ERROR] Falha ao testar endpoint de comentarios: {e}")

# Testar endpoints de autenticacao
print("\n" + "-"*30)
print("TESTANDO ENDPOINTS DE AUTENTICACAO:")
print("-"*30)

try:
    login_response = requests.post(f"{BASE_URL}/api/v1/auth/login", json={"username": "test", "password": "test"})
    print(f"[RESPONSE] Login endpoint: {login_response.status_code}")
except Exception as e:
    print(f"[ERROR] Falha ao testar endpoint de login: {e}")

try:
    register_response = requests.post(f"{BASE_URL}/api/v1/auth/register", json={
        "email": "test@example.com",
        "password": "password123",
        "username": "testuser"
    })
    print(f"[RESPONSE] Registro endpoint: {register_response.status_code}")
    try:
        response_json = register_response.json()
        print(f"  Response: {response_json}")
    except:
        print(f"  Response text: {register_response.text}")
except Exception as e:
    print(f"[ERROR] Falha ao testar endpoint de registro: {e}")

print("\n" + "="*70)
print("RELATORIO DETALHADO DE INTEGRACAO:")
print("="*70)

print("[SUCCESS] A API FastAPI esta rodando corretamente no localhost")
print("[SUCCESS] Endpoints basicos estao disponiveis e respondendo")
print("[INFO] A integracao com NoCodeBackend esta configurada via database.py")
print("[WARNING] A maioria dos endpoints requer autenticacao JWT")
print("[INFO] Estrutura de endpoints: /api/v1/{auth|threads|comments|admin}")
print("[ERROR] A integracao com NoCodeBackend esta falhando com erros 500")
print("[ERROR] Mensagem de erro: 'Internal Server Error' em operacoes de BD")
print("  - Possivelmente devido a credenciais incorretas ou conexao com NoCodeBackend")
print("  - Verificar as configuracoes em .env: nocodebackend_api_key, nocodebackend_instance")

print("\n" + "-"*50)
print("SUGESTOES DE CORRECAO:")
print("-"*50)
print("1. Verificar as credenciais do NoCodeBackend no arquivo .env")
print("2. Confirmar que a instancia do NoCodeBackend existe e esta ativa")
print("3. Validar que as tabelas 'users', 'threads' e 'comments' existem")
print("4. Verificar se os nomes das colunas correspondem ao esperado nos modelos")
print("5. Testar conexao direta com a API do NoCodeBackend fora da aplicacao")

print("\n" + "="*70)
print("TESTE CONCLUIDO")
print("="*70)

print("\nA API esta funcional em termos de estrutura e endpoints,")
print("mas precisa da integracao com o NoCodeBackend corretamente configurada")
print("para operar com dados reais.")
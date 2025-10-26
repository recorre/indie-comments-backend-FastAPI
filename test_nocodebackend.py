import httpx
import json
from app.config import settings

async def test_nocodebackend_connection():
    """Testa conexão direta com NoCodeBackend"""
    print("=== TESTANDO CONEXÃO DIRETA COM NOCODEBACKEND ===")

    base_url = settings.nocodebackend_base_url
    api_key = settings.nocodebackend_api_key
    instance = settings.nocodebackend_instance

    print(f"Base URL: {base_url}")
    print(f"Instance: {instance}")
    print(f"API Key: {api_key[:10]}...")

    client = httpx.AsyncClient(
        timeout=httpx.Timeout(30.0),
        headers={"Authorization": f"Bearer {api_key}", "Instance": instance}
    )

    try:
        # Teste 1: Listar usuários
        print("\n--- Teste 1: Listar usuários ---")
        response = await client.get(f"{base_url}/read/users?Instance={instance}")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Usuários encontrados: {len(data.get('data', []))}")
            if data.get('data'):
                print(f"Primeiro usuário: {data['data'][0]}")
        else:
            print(f"Erro: {response.text}")

        # Teste 2: Listar threads
        print("\n--- Teste 2: Listar threads ---")
        response = await client.get(f"{base_url}/read/threads?Instance={instance}")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Threads encontradas: {len(data.get('data', []))}")
            if data.get('data'):
                print(f"Primeira thread: {data['data'][0]}")
        else:
            print(f"Erro: {response.text}")

        # Teste 3: Listar comentários
        print("\n--- Teste 3: Listar comentários ---")
        response = await client.get(f"{base_url}/read/comments?Instance={instance}")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Comentários encontrados: {len(data.get('data', []))}")
            if data.get('data'):
                print(f"Primeiro comentário: {data['data'][0]}")
        else:
            print(f"Erro: {response.text}")

        # Teste 4: Testar view JOIN
        print("\n--- Teste 4: View JOIN admin_comments_view ---")
        response = await client.get(f"{base_url}/read/join/admin_comments_view?Instance={instance}")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Registros na view: {len(data)}")
            if data:
                print(f"Primeiro registro da view: {data[0]}")
                # Verificar se tem os campos esperados
                first_record = data[0]
                expected_fields = ['id', 'thread_id', 'title', 'url', 'author_name', 'content', 'is_approved', 'created_at']
                present_fields = [field for field in expected_fields if field in first_record]
                print(f"Campos presentes: {present_fields}")
                print(f"Todos os campos disponíveis: {list(first_record.keys())}")
        else:
            print(f"Erro: {response.text}")

        # Teste 7: Criar uma thread de teste
        print("\n--- Teste 7: Criar thread de teste ---")
        import time
        test_thread = {
            "external_page_id": f"test-thread-{int(time.time())}",
            "usuario_proprietario_id": 1,  # Usar ID de usuário existente
            "title": "Test Page Title",
            "url": "https://example.com/test-page"
        }
        response = await client.post(f"{base_url}/create/threads?Instance={instance}", json=test_thread)
        print(f"Status: {response.status_code}")
        if response.status_code == 201:
            data = response.json()
            print(f"Thread criada: {data}")
            print(f"Payload enviado: {test_thread}")
        else:
            print(f"Erro: {response.text}")
            print(f"Payload enviado: {test_thread}")

        # Teste 8: Verificar se thread foi criada
        print("\n--- Teste 8: Verificar threads após criação ---")
        response = await client.get(f"{base_url}/read/threads?Instance={instance}")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Threads encontradas: {len(data.get('data', []))}")
            if data.get('data'):
                print(f"Última thread: {data['data'][-1]}")
        else:
            print(f"Erro: {response.text}")

        # Teste 6: Criar um usuário de teste com valores simples
        print("\n--- Teste 6: Criar usuário de teste ---")
        import time
        test_user = {
            "email": f"testuser{int(time.time())}@example.com",
            "password_hash": "simple_password",
            "api_key": f"api_key_{int(time.time())}",
            "plan_level": "free",
            "is_supporter": 0,
            "name": "Test User"
        }
        response = await client.post(f"{base_url}/create/users?Instance={instance}", json=test_user)
        print(f"Status: {response.status_code}")
        if response.status_code == 201:
            data = response.json()
            print(f"Usuário criado: {data}")
            print(f"Payload enviado: {test_user}")
        else:
            print(f"Erro: {response.text}")
            print(f"Payload enviado: {test_user}")

        # Teste 5: Buscar usuário específico
        print("\n--- Teste 5: Buscar usuário por email ---")
        response = await client.post(f"{base_url}/search/users?Instance={instance}", json={"email": "test@example.com"})
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Usuários encontrados: {len(data.get('data', []))}")
        else:
            print(f"Erro: {response.text}")

    except Exception as e:
        print(f"Erro de conexão: {e}")
    finally:
        await client.aclose()

if __name__ == "__main__":
    import asyncio
    asyncio.run(test_nocodebackend_connection())
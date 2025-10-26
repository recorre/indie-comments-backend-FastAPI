# Indie Comments API

Uma API FastAPI para sistema de comentários independentes (indie comments), integrada com NoCodeBackend como backend de dados. Permite criação de threads de discussão, comentários aninhados, moderação e controle de usuários.

## 🚀 Funcionalidades

- **Registro e Autenticação**: Usuários podem se registrar e fazer login, recebendo API Keys para autenticação
- **Threads (Discussões)**: Criação lazy de threads em páginas web, com limites por plano de usuário
- **Comentários Aninhados**: Sistema de comentários com respostas (árvore), moderação pendente
- **Administração**: Dashboard para moderadores aprovarem comentários e listar pendentes
- **CORS**: Suporte a embedding em sites externos
- **Compensações NoCodeBackend**: Lógica manual para limitações do backend (cascata, unicidade)

## 🏗️ Arquitetura

- **Framework**: FastAPI (assíncrono)
- **Backend**: NoCodeBackend via HTTP API
- **Autenticação**: API Key via header Bearer
- **Modelos**: Pydantic com validação
- **Segurança**: bcrypt para senhas, UUID para API keys
- **Aninhamento**: Algoritmo O(n) para árvore de comentários

## 📁 Estrutura do Projeto

```
indie-comments-python/
├── main.py                 # Aplicação FastAPI principal
├── requirements.txt        # Dependências Python
├── .env.example           # Exemplo de variáveis de ambiente
├── .env                   # Configurações reais (não versionado)
├── script_de_mockup.py    # Script de testes para NoCodeBackend
├── app/
│   ├── __init__.py
│   ├── config.py          # Configurações pydantic-settings
│   ├── database.py        # Cliente HTTP para NoCodeBackend
│   ├── security.py        # Funções de segurança (hash, API key)
│   ├── dependencies.py    # Dependências FastAPI (autenticação)
│   ├── utils.py           # Utilitários (build_comment_tree)
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py        # Modelos de usuário
│   │   ├── thread.py      # Modelos de thread
│   │   └── comment.py     # Modelos de comentário
│   └── routers/
│       ├── __init__.py
│       ├── auth.py        # Rotas de autenticação
│       ├── threads.py     # Rotas de threads
│       ├── comments.py    # Rotas de comentários
│       └── admin.py       # Rotas de administração
```

## 🛠️ Instalação e Execução

### Pré-requisitos
- Python 3.8+
- Conta NoCodeBackend com API key e instance

### Passos

1. **Clone o repositório**:
   ```bash
   git clone <repo-url>
   cd indie-comments-python
   ```

2. **Crie ambiente virtual**:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

3. **Instale dependências**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure variáveis de ambiente**:
   ```bash
   cp .env.example .env
   # Edite .env com suas credenciais NoCodeBackend
   ```

5. **Execute a aplicação**:
   ```bash
   python main.py
   ```

6. **Acesse**:
   - API: http://localhost:8000
   - Documentação: http://localhost:8000/docs
   - Health check: http://localhost:8000/health

## 📚 API Endpoints

### Autenticação
- `POST /api/v1/auth/register` - Registrar novo usuário
- `POST /api/v1/auth/login` - Login e obter API key

### Threads
- `POST /api/v1/threads/` - Criar/obter thread (lazy creation)
- `GET /api/v1/threads/{thread_id}/status` - Status público da thread
- `DELETE /api/v1/threads/{thread_id}` - Deletar thread (com cascata)

### Comentários
- `GET /api/v1/comments/{thread_id}` - Listar comentários aprovados (árvore)
- `POST /api/v1/comments/` - Criar comentário (pendente de moderação)

### Administração
- `PUT /api/v1/admin/comments/{comment_id}/approve` - Aprovar comentário
- `GET /api/v1/admin/comments/pending` - Listar comentários pendentes

## 🔧 Configuração

### Variáveis de Ambiente (.env)

```env
NOCODEBACKEND_BASE_URL=https://openapi.nocodebackend.com
NOCODEBACKEND_API_KEY=sua_api_key_aqui
NOCODEBACKEND_INSTANCE=sua_instance_aqui
SECRET_KEY=sua_secret_key_aqui
ALLOWED_ORIGINS=["http://localhost:3000"]
CACHE_TTL_SECONDS=60
```

### NoCodeBackend

A API assume tabelas criadas no NoCodeBackend com a seguinte estrutura:

#### Tabela `users`
- `id` (integer): ID único do usuário
- `email` (string): Email do usuário (único)
- `password_hash` (string): Hash da senha
- `api_key` (string): Chave API única para autenticação
- `plan_level` (string): Nível do plano (free, supporter, etc.)
- `is_supporter` (integer): Flag se é apoiador (0/1)
- `name` (string): Nome do usuário
- `max_sites` (integer): Número máximo de sites permitidos
- `created_at` (datetime): Data de criação

#### Tabela `threads`
- `id` (integer): ID único da thread
- `usuario_proprietario_id` (integer): ID do usuário proprietário (FK para users.id)
- `external_page_id` (string): ID externo da página
- `url` (string): URL da página
- `title` (string): Título da página
- `is_active` (integer): Flag se está ativa (0/1)
- `moderation_enabled` (integer): Flag se moderação está habilitada (0/1)
- `created_at` (datetime): Data de criação

#### Tabela `comments`
- `id` (integer): ID único do comentário
- `thread_referencia_id` (integer): ID da thread (FK para threads.id)
- `parent_referencia_id` (integer): ID do comentário pai (opcional, para comentários aninhados)
- `author_name` (string): Nome do autor
- `author_email` (string): Email do autor (para hash)
- `content` (string): Conteúdo do comentário
- `is_approved` (integer): Flag se está aprovado (0/1)
- `created_at` (datetime): Data de criação

#### View `admin_comments_view`
View JOIN que combina as três tabelas para facilitar a moderação:
- Combina dados de `comments`, `threads` e `users`
- Usada para listar comentários pendentes de moderação
- `threads`: id, thread_id, usuario_proprietario_id, page_title, page_url, is_active, moderation_enabled, created_at
- `comments`: id, thread_referencia_id, parent_referencia_id, author_name, author_email, content, is_approved, created_at
- `admin_comments_view`: View JOIN para otimização de moderação

## 🧪 Testes

### Health Check
```bash
curl http://localhost:8000/health
# {"status":"healthy","backend":"NoCodeBackend"}
```

### Script de Mockup
Execute `script_de_mockup.py` para testar integração com NoCodeBackend:
```bash
python script_de_mockup.py
```

## 🔒 Segurança

- **API Keys**: UUID4 únicos para autenticação
- **Senhas**: Hash bcrypt com salt 12 rounds
- **Validação**: Pydantic para entrada/saída
- **CORS**: Configurado para origens permitidas
- **Unicidade**: Verificação manual de email/API key (compensação NoCodeBackend)

## ⚡ Otimizações

- **Lazy Creation**: Threads criadas apenas quando necessário
- **JOIN View**: Consulta única para listagem de moderação
- **Aninhamento O(n)**: Construção eficiente de árvore de comentários
- **Paginação**: Controle de limite/offset em listagens

## 🚀 Deploy

### Produção
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🤝 Contribuição

1. Fork o projeto
2. Crie branch para feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova feature'`)
4. Push para branch (`git push origin feature/nova-feature`)
5. Abra Pull Request

## 📄 Licença

Este projeto está sob licença MIT. Veja o arquivo LICENSE para detalhes.

## 📞 Suporte

Para questões ou bugs, abra uma issue no repositório.
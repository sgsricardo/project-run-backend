# 🎮🏃 Running Game - Backend

Backend do aplicativo de corrida gamificado com feedback em tempo real.

## 📋 Visão Geral

Este projeto segue **Spec-Driven Development (SDD)**, onde as especificações são criadas **antes** do código. As specs definem:

- **API**: Contratos OpenAPI (`specs/api/openapi.yaml`)
- **Domínio**: Regras de negócio (`specs/domain/`)
- **Eventos**: Esquemas de eventos em tempo real (`specs/events/`)

## 🚀 Quick Start

### Pré-requisitos

- Python 3.12+
- Docker e Docker Compose
- PostgreSQL (via Docker)

### Instalação

1. **Clone o repositório** (quando disponível)

2. **Configure o ambiente**:
```bash
cd backend
cp .env.example .env  # (criar .env.example depois)
```

3. **Inicie os serviços**:
```bash
docker-compose up -d
```

Isso iniciará:
- PostgreSQL (TimescaleDB) na porta 5432
- Redis na porta 6379

4. **Instale as dependências**:
```bash
pip install -r requirements.txt
```

5. **Execute as migrations** (quando criadas):
```bash
alembic upgrade head
```

6. **Inicie o servidor** (quando implementado):
```bash
uvicorn app.main:app --reload --port 8000
```

## 📁 Estrutura do Projeto

```
backend/
├── specs/                    # Especificações (FONTE DA VERDADE)
│   ├── api/
│   │   └── openapi.yaml     # Especificação OpenAPI completa
│   ├── domain/
│   │   └── comparison.md    # Regras de negócio da engine de comparação
│   └── events/
│       ├── audio_events.schema.json  # Schema JSON dos eventos
│       └── audio_events.md           # Documentação dos eventos
├── app/                      # Código da aplicação (a ser implementado)
│   ├── main.py
│   ├── api/
│   ├── services/
│   └── models/
├── tests/                    # Testes (a ser implementado)
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## 📚 Especificações

### API (OpenAPI)

A especificação completa da API está em `specs/api/openapi.yaml`. Para visualizar:

```bash
# Instalar ferramenta OpenAPI
npm install -g @redocly/cli

# Servir documentação interativa
redocly preview-docs specs/api/openapi.yaml
```

Ou acesse `http://localhost:8000/docs` quando o servidor estiver rodando (Swagger UI automático do FastAPI).

### Domínio

- `specs/domain/comparison.md`: Engine de comparação em tempo real

### Eventos

- `specs/events/audio_events.schema.json`: Schema JSON dos eventos sonoros
- `specs/events/audio_events.md`: Documentação detalhada dos eventos

## 🧪 Desenvolvimento

### Regra de Ouro

> **Se não está na spec, não entra no código.**

### Fluxo de Desenvolvimento

1. **Criar/Atualizar Spec**
   - Atualizar `openapi.yaml` para novos endpoints
   - Atualizar `comparison.md` para novas regras de negócio
   - Atualizar `audio_events.schema.json` para novos eventos

2. **Gerar Testes**
   - Criar testes baseados na spec
   - Testes devem falhar inicialmente (TDD)

3. **Implementar Código Mínimo**
   - Implementar apenas o necessário para passar nos testes
   - Seguir a spec rigorosamente

4. **Validar**
   - Executar testes
   - Validar contra a spec

### Executar Testes

```bash
pytest tests/ -v --cov=app
```

## 🔧 Configuração

### Variáveis de Ambiente

Criar arquivo `.env`:

```env
# Database
DATABASE_URL=postgresql://runninggame:runninggame_dev@localhost:5432/runninggame

# Redis
REDIS_URL=redis://localhost:6379

# JWT
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Strava API
STRAVA_CLIENT_ID=your-client-id
STRAVA_CLIENT_SECRET=your-client-secret
STRAVA_REDIRECT_URI=http://localhost:8000/api/v1/integrations/strava/callback
```

## 📦 Endpoints Principais (MVP)

- `POST /auth/login` - Autenticação
- `POST /auth/register` - Registro
- `POST /integrations/strava/connect` - Conectar Strava
- `POST /workouts/import` - Importar workout
- `POST /challenge/start` - Iniciar desafio
- `POST /challenge/{id}/live-update` - Atualização em tempo real
- `POST /challenge/{id}/end` - Finalizar desafio

Ver `specs/api/openapi.yaml` para documentação completa.

## 🎯 MVP Roadmap

- [x] Criar especificações (API + Domínio + Eventos)
- [ ] Implementar autenticação básica
- [ ] Implementar integração Strava
- [ ] Implementar engine de comparação
- [ ] Implementar endpoints de challenge
- [ ] Testes automatizados
- [ ] Deploy em ambiente de staging

## 🤝 Contribuindo

Este projeto segue SDD. Antes de implementar qualquer funcionalidade:

1. Atualize ou crie a spec correspondente
2. Valide a spec com o time
3. Gere testes
4. Implemente o código

## 📄 Licença

[Definir licença]

## 📞 Contato

[Informações de contato]

# 📚 Especificações - Running Game

Este diretório contém **todas as especificações** do projeto seguindo Spec-Driven Development (SDD).

> **⚠️ REGRA DE OURO**: Se não está na spec, não entra no código.

---

## 📁 Estrutura

```
specs/
├── api/                    # Especificações da API REST
│   └── openapi.yaml       # OpenAPI 3.0 completa
├── domain/                 # Regras de negócio
│   └── comparison.md      # Engine de comparação em tempo real
└── events/                 # Eventos em tempo real
    ├── audio_events.schema.json  # Schema JSON dos eventos
    └── audio_events.md           # Documentação detalhada
```

---

## 📖 Índice de Especificações

### 1. API REST (`api/openapi.yaml`)

**OpenAPI 3.0** completa com todos os endpoints do MVP:

- ✅ Autenticação (`/auth/login`, `/auth/register`)
- ✅ Integrações (`/integrations/strava/*`)
- ✅ Workouts (`/workouts/*`)
- ✅ Challenges (`/challenge/*`)
- ✅ Usuários (`/users/me`)

**Como visualizar:**
- Swagger UI: `http://localhost:8000/docs` (quando o servidor estiver rodando)
- Redoc: `redocly preview-docs specs/api/openapi.yaml`

---

### 2. Domínio - Engine de Comparação (`domain/comparison.md`)

**Regras de negócio** da engine de comparação em tempo real:

- Algoritmo de cálculo de distância virtual
- Estados da comparação (WINNING, CLOSE, LOSING)
- Transições e histerese
- Regras específicas por modo (ghost, monster, pvp)
- Tratamento de casos especiais
- Exemplos de cálculo

**Conceitos-chave:**
- Distância virtual: diferença entre usuário e oponente
- Delta de tempo: diferença de tempo para mesma distância
- Interpolação: calcular posição do oponente entre pontos

---

### 3. Eventos Sonoros (`events/`)

#### `audio_events.schema.json`

**Schema JSON** para validação de eventos:

- Tipos de eventos (enum)
- Estrutura do payload
- Validação de campos

#### `audio_events.md`

**Documentação completa** dos eventos:

- Lista de todos os eventos
- Condições de disparo
- Prioridades
- Mapeamento para áudios
- Exemplos de sequências

**Eventos principais:**
- `USER_LEADING`, `OPPONENT_APPROACHING`
- `MONSTER_APPROACHING`, `MONSTER_DISTANCE_10M`, `MONSTER_DISTANCE_5M`
- `GAME_OVER`, `VICTORY`
- `USER_TAKING_LEAD`, `USER_FALLING_BEHIND`

---

## 🔄 Fluxo de Desenvolvimento

1. **Criar/Atualizar Spec**
   - Antes de implementar, atualize a spec correspondente
   - Valide com o time/produto

2. **Gerar Testes**
   - Crie testes baseados na spec
   - Testes devem validar o comportamento descrito

3. **Implementar Código**
   - Implemente apenas o necessário para satisfazer a spec
   - **Nenhuma lógica fora da spec**

4. **Validar**
   - Execute testes
   - Valide contra a spec

---

## ✅ Checklist de Validação

Antes de considerar uma spec completa:

- [ ] API: Todos os endpoints têm request/response definidos
- [ ] API: Schemas estão completos e válidos
- [ ] Domínio: Regras de negócio estão claras e testáveis
- [ ] Domínio: Casos especiais estão cobertos
- [ ] Eventos: Todos os eventos estão documentados
- [ ] Eventos: Schema JSON valida corretamente

---

## 📝 Convenções

### Versionamento

- Especs são versionadas com número de versão no cabeçalho
- Mudanças quebradores (breaking changes) incrementam versão major
- Adições incrementam versão minor
- Correções incrementam versão patch

### Formato

- **OpenAPI**: YAML 3.0
- **Domínio**: Markdown com exemplos
- **Eventos**: JSON Schema + Markdown

---

## 🚀 Próximos Passos

Com as specs criadas, o próximo passo é:

1. ✅ Validar specs com stakeholders
2. ⏳ Gerar testes automatizados baseados nas specs
3. ⏳ Implementar código mínimo para satisfazer specs
4. ⏳ Validar implementação contra specs

---

**Versão**: 1.0  
**Última atualização**: 2024

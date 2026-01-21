# Especificação de Domínio: Engine de Comparação

## 1. Visão Geral

A engine de comparação é o **coração do sistema**. Ela compara, em tempo real, o desempenho do usuário atual com o desempenho de um oponente (ghost run, monstro, ou outro usuário) e calcula a distância virtual entre eles.

---

## 2. Conceitos Fundamentais

### 2.1 Distância Virtual

A **distância virtual** é a distância que o usuário estaria na frente ou atrás do oponente, se ambos estivessem correndo na mesma pista ao mesmo tempo.

- **Valor negativo** (`virtual_distance < 0`): Usuário está **na frente** do oponente
- **Valor positivo** (`virtual_distance > 0`): Usuário está **atrás** do oponente
- **Valor zero** (`virtual_distance = 0`): Usuários estão **empatados**

### 2.2 Delta de Tempo

O **delta de tempo** é a diferença entre o tempo que o usuário levou para percorrer uma determinada distância e o tempo que o oponente levou para percorrer a mesma distância.

```
delta_time = user_time_at_distance - opponent_time_at_distance
```

### 2.3 Oponente

O oponente pode ser:
- Um **ghost run**: Uma corrida passada do próprio usuário ou de outro atleta
- Um **monstro virtual**: Um personagem com comportamento pré-definido
- Um **PvP**: Outro usuário correndo em tempo real ou assincronamente

---

## 3. Algoritmo de Comparação

### 3.1 Fórmula Base

A cada intervalo de atualização (padrão: **5 segundos**), o sistema:

1. **Captura** a distância acumulada do usuário
2. **Calcula** o tempo que o oponente levou para percorrer a mesma distância
3. **Calcula** o delta de tempo
4. **Converte** o delta em distância virtual

```python
# Pseudocódigo
def calculate_virtual_distance(
    user_distance: float,
    user_time: float,
    opponent_workout_points: List[WorkoutPoint]
) -> float:
    # 1. Encontrar o ponto do oponente na mesma distância
    opponent_point = find_point_by_distance(opponent_workout_points, user_distance)
    
    # 2. Calcular delta de tempo
    opponent_time = opponent_point.timestamp
    delta_time = user_time - opponent_time
    
    # 3. Calcular velocidade do oponente nesse ponto
    opponent_speed = opponent_point.speed  # em m/s
    
    # 4. Converter delta em distância virtual
    virtual_distance = delta_time * opponent_speed
    
    return virtual_distance
```

### 3.2 Interpolação de Pontos

Se a distância exata não existir nos pontos do oponente, o sistema deve **interpolar** linearmente entre os dois pontos mais próximos.

```python
def interpolate_point(points: List[WorkoutPoint], target_distance: float) -> WorkoutPoint:
    # Encontrar os dois pontos adjacentes
    point_before = find_point_before(points, target_distance)
    point_after = find_point_after(points, target_distance)
    
    # Interpolar linearmente
    distance_ratio = (target_distance - point_before.distance) / (point_after.distance - point_before.distance)
    
    interpolated_timestamp = point_before.timestamp + (point_after.timestamp - point_before.timestamp) * distance_ratio
    interpolated_speed = point_before.speed + (point_after.speed - point_before.speed) * distance_ratio
    
    return WorkoutPoint(
        timestamp=interpolated_timestamp,
        distance_accumulated=target_distance,
        speed=interpolated_speed
    )
```

---

## 4. Estados da Comparação

### 4.1 Estados Possíveis

O sistema define **3 estados** principais:

| Estado | Condição | Descrição |
|--------|----------|-----------|
| **WINNING** | `virtual_distance < -5m` | Usuário está **na frente** por mais de 5 metros |
| **CLOSE** | `-5m <= virtual_distance <= 5m` | Usuário e oponente estão **muito próximos** (empate técnico) |
| **LOSING** | `virtual_distance > 5m` | Usuário está **atrás** por mais de 5 metros |

### 4.2 Transições de Estado

As transições entre estados devem ser **suaves** e não gerar "flashing" (mudança rápida de estado).

**Regra de histerese**: Para mudar de estado, a diferença deve ultrapassar o limiar por pelo menos **2 segundos** consecutivos.

```python
class StateMachine:
    def __init__(self):
        self.current_state = "CLOSE"
        self.state_start_time = time.now()
        self.min_state_duration = 2.0  # segundos
    
    def update_state(self, virtual_distance: float, current_time: float):
        # Calcular novo estado desejado
        if virtual_distance < -5:
            desired_state = "WINNING"
        elif virtual_distance > 5:
            desired_state = "LOSING"
        else:
            desired_state = "CLOSE"
        
        # Aplicar histerese
        if desired_state != self.current_state:
            if (current_time - self.state_start_time) >= self.min_state_duration:
                self.current_state = desired_state
                self.state_start_time = current_time
```

---

## 5. Regras Específicas por Modo

### 5.1 Ghost Run (Modo: `ghost`)

- **Comportamento**: O oponente é uma corrida passada, comportamento fixo
- **Regra de vitória**: Usuário vence se terminar a corrida com `virtual_distance < 0`
- **GAME OVER**: Não aplicável

### 5.2 Monster (Modo: `monster`)

- **Comportamento**: O monstro "persegue" o usuário
- **Regra de perseguição**: Se `virtual_distance > 0` por mais de **10 segundos consecutivos**, o monstro alcança o usuário
- **GAME OVER**: Disparado quando o monstro alcança
- **Tipos de monstros**:
  - `basic`: Perseguição constante
  - `aggressive`: Aumenta velocidade quando está próximo
  - `hunter`: Estratégias de bloqueio em curvas

```python
def check_monster_game_over(virtual_distance: float, losing_duration: float) -> bool:
    """
    Verifica se o monstro alcançou o usuário.
    
    Args:
        virtual_distance: Distância virtual atual
        losing_duration: Tempo consecutivo que o usuário está perdendo
    
    Returns:
        True se GAME OVER, False caso contrário
    """
    if virtual_distance > 0 and losing_duration >= 10.0:
        return True
    return False
```

### 5.3 PvP (Modo: `pvp`)

- **Comportamento**: Dois usuários correndo em tempo real ou assincronamente
- **Regra de vitória**: Usuário vence se terminar com `virtual_distance < 0`
- **GAME OVER**: Não aplicável (a corrida sempre termina naturalmente)

---

## 6. Frequência de Atualização

### 6.1 Padrão

- **Intervalo padrão**: 5 segundos
- **Intervalo mínimo**: 1 segundo (para testes ou alta precisão)
- **Intervalo máximo**: 10 segundos (não recomendado)

### 6.2 Quando Atualizar

O sistema atualiza quando:
1. O app mobile envia um update via `/challenge/{challenge_id}/live-update`
2. O intervalo mínimo desde a última atualização foi atingido
3. Houve mudança significativa de estado (opcional, para otimização)

---

## 7. Tratamento de Casos Especiais

### 7.1 Usuário Não Iniciou a Corrida

- **Estado inicial**: `CLOSE`
- **Virtual distance**: `0`
- **Mensagem**: Aguardando início do treino

### 7.2 Usuário Parou (Pace = 0)

- Se o pace for **0 ou negativo** por mais de **30 segundos**:
  - Considerar treino **pausado**
  - **Congelar** a comparação no último estado válido
  - Não atualizar `virtual_distance` até o usuário retomar

### 7.3 Distância do Usuário Maior que a do Oponente

- Se `user_distance > opponent_total_distance`:
  - Usuário **venceu** tecnicamente (percorreu mais distância)
  - Retornar estado `WINNING`
  - `virtual_distance` = distância excedente (negativa)

### 7.4 Dados Incompletos do Oponente

- Se o oponente não tiver pontos suficientes:
  - Usar o **último ponto disponível** e extrapolar velocidade média
  - Ou retornar erro se não houver dados suficientes

---

## 8. Validações

### 8.1 Validações de Entrada

- `distance_accumulated >= 0`
- `current_pace > 0` (pace válido)
- `timestamp` deve ser crescente
- Workout do oponente deve ter pelo menos **10 pontos** de dados

### 8.2 Validações de Saída

- `virtual_distance` deve estar entre `-1000` e `+1000` metros (limites razoáveis)
- Se fora dos limites, retornar o limite mais próximo e logar warning

---

## 9. Performance

### 9.1 Otimização

- **Cache** dos pontos do oponente em memória (Redis)
- **Indexação** por distância para busca rápida (árvore binária ou array ordenado)
- **Batch updates**: Processar múltiplos updates de uma vez (se necessário)

### 9.2 Latência Alvo

- **Latência máxima**: 100ms (p95)
- **Latência média**: 50ms (p50)

---

## 10. Exemplos de Cálculo

### Exemplo 1: Usuário na Frente

```
Oponente: 1000m em 300s (pace 5:00/km)
Usuário: 1000m em 280s (pace 4:40/km)

delta_time = 280 - 300 = -20s
opponent_speed = 1000 / 300 = 3.33 m/s

virtual_distance = -20 * 3.33 = -66.6m

Resultado: WINNING (usuário está 66.6m na frente)
```

### Exemplo 2: Empate Técnico

```
Oponente: 500m em 150s
Usuário: 500m em 148s

delta_time = 148 - 150 = -2s
opponent_speed = 500 / 150 = 3.33 m/s

virtual_distance = -2 * 3.33 = -6.66m

Resultado: CLOSE (diferença menor que 5m, mas usuário ligeiramente na frente)
```

### Exemplo 3: Monstro Aproximando

```
Usuário está perdendo há 8 segundos consecutivos
virtual_distance atual = 12m

Estado: LOSING
Losing duration: 8s < 10s → NÃO GAME OVER

Após 2 segundos mais:
Losing duration: 10s >= 10s → GAME OVER disparado
```

---

## 11. Referências de Implementação

### Estrutura de Dados

```python
class ComparisonResult:
    comparison_state: Literal["WINNING", "CLOSE", "LOSING"]
    virtual_distance: float  # metros
    time_delta: float  # segundos
    user_distance: float  # metros
    opponent_distance: float  # metros
    events: List[AudioEvent]  # eventos sonoros
    game_over: bool
```

### Interface da Engine

```python
class ComparisonEngine:
    def __init__(self, opponent_workout: WorkoutDetail):
        self.opponent_workout = opponent_workout
        self.state_machine = StateMachine()
        self.monster_losing_duration = 0.0
    
    def update(
        self,
        user_distance: float,
        user_time: float,
        current_timestamp: float
    ) -> ComparisonResult:
        """
        Atualiza a comparação e retorna o resultado.
        """
        # 1. Calcular virtual distance
        # 2. Determinar estado
        # 3. Verificar regras específicas (monster, etc)
        # 4. Gerar eventos sonoros
        # 5. Retornar resultado
        pass
```

---

## 12. Testes Esperados

### Testes Unitários

1. **Cálculo básico de virtual_distance**
   - Usuário mais rápido → virtual_distance negativo
   - Usuário mais lento → virtual_distance positivo
   - Empate → virtual_distance próximo de zero

2. **Transições de estado**
   - WINNING → CLOSE → LOSING
   - Histerese funcionando corretamente

3. **Interpolação**
   - Distância intermediária entre pontos
   - Distância antes do primeiro ponto
   - Distância depois do último ponto

4. **Monster GAME OVER**
   - Dispara após 10s de losing consecutivo
   - Não dispara se usuário recupera antes de 10s

### Testes de Integração

1. **Fluxo completo de um treino**
   - Início → meio → fim
   - Estados mudando conforme esperado

2. **Múltiplos usuários simultâneos**
   - Performance mantida
   - Sem interferência entre desafios

---

**Versão**: 1.0  
**Última atualização**: 2024  
**Autor**: Running Game Team

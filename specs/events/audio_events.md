# Especificação de Eventos Sonoros

## 1. Visão Geral

Este documento descreve os **eventos sonoros** que o backend envia ao app mobile durante um desafio de corrida. O app mobile é responsável por **reproduzir os áudios** correspondentes.

---

## 2. Tipos de Eventos

### 2.1 Eventos de Comparação

#### `USER_LEADING`
- **Descrição**: Usuário está na frente do oponente
- **Condição**: `virtual_distance < -5m` e estado mudou para WINNING
- **Intensidade**: MEDIUM
- **Som sugerido**: Passos leves, música motivacional suave
- **Frequência**: Uma vez quando entra no estado, depois a cada 30s se mantiver

#### `OPPONENT_APPROACHING`
- **Descrição**: Oponente está se aproximando do usuário
- **Condição**: `virtual_distance` está diminuindo (de negativo para próximo de zero, ou de positivo para mais positivo)
- **Intensidade**: HIGH
- **Som sugerido**: Passos pesados se aproximando, respiração acelerada
- **Frequência**: A cada vez que a distância diminui mais de 2m

#### `USER_TAKING_LEAD`
- **Descrição**: Usuário ultrapassou o oponente
- **Condição**: Transição de LOSING/CLOSE para WINNING
- **Intensidade**: HIGH
- **Som sugerido**: Grito de vitória, aplausos
- **Frequência**: Uma vez por transição

#### `USER_FALLING_BEHIND`
- **Descrição**: Usuário ficou para trás do oponente
- **Condição**: Transição de WINNING/CLOSE para LOSING
- **Intensidade**: MEDIUM
- **Som sugerido**: Alerta de urgência, "Não desista!"
- **Frequência**: Uma vez por transição

---

### 2.2 Eventos de Monstro

#### `MONSTER_APPROACHING`
- **Descrição**: Monstro está se aproximando do usuário
- **Condição**: `virtual_distance > 0` e está aumentando (monstro ganhando terreno)
- **Intensidade**: HIGH → CRITICAL (aumenta com a distância)
- **Som sugerido**: Rugido, passos pesados, respiração pesada do monstro
- **Frequência**: A cada 5 segundos enquanto o monstro está se aproximando

#### `MONSTER_DISTANCE_10M`
- **Descrição**: Monstro está a 10 metros do usuário
- **Condição**: `virtual_distance >= 10` e `virtual_distance < 10.5` (primeira vez nesse intervalo)
- **Intensidade**: HIGH
- **Som sugerido**: Alerta de perigo, "Está chegando perto!"
- **Frequência**: Uma vez ao entrar nesse intervalo

#### `MONSTER_DISTANCE_5M`
- **Descrição**: Monstro está a 5 metros do usuário
- **Condição**: `virtual_distance >= 5` e `virtual_distance < 5.5` (primeira vez nesse intervalo)
- **Intensidade**: CRITICAL
- **Som sugerido**: Grito de pânico, "Ele está muito perto!"
- **Frequência**: Uma vez ao entrar nesse intervalo

#### `GAME_OVER`
- **Descrição**: Monstro alcançou o usuário
- **Condição**: `losing_duration >= 10s` no modo monster
- **Intensidade**: CRITICAL
- **Som sugerido**: Rugido final, som de derrota
- **Frequência**: Uma vez (dispara o fim do desafio)

---

### 2.3 Eventos de Vitória e Motivação

#### `VICTORY`
- **Descrição**: Usuário venceu o desafio
- **Condição**: Desafio finalizado e `virtual_distance < 0`
- **Intensidade**: HIGH
- **Som sugerido**: Música de vitória, aplausos, comemoração
- **Frequência**: Uma vez ao finalizar

#### `ENCOURAGEMENT`
- **Descrição**: Mensagem motivacional genérica
- **Condição**: Ativado periodicamente ou quando o usuário está em dificuldade
- **Intensidade**: MEDIUM
- **Som sugerido**: Frases motivacionais variadas
- **Frequência**: A cada 60 segundos ou quando detectado esforço alto

---

### 2.4 Eventos de Pace

#### `PACE_DROP`
- **Descrição**: Usuário diminuiu o pace significativamente
- **Condição**: `current_pace` aumentou mais de 15 segundos/km em relação ao pace médio
- **Intensidade**: MEDIUM
- **Som sugerido**: Alerta, "Acelera um pouco!"
- **Frequência**: Uma vez quando detectado

#### `PACE_INCREASE`
- **Descrição**: Usuário aumentou o pace significativamente
- **Condição**: `current_pace` diminuiu mais de 15 segundos/km
- **Intensidade**: LOW
- **Som sugerido**: Confirmação positiva
- **Frequência**: Uma vez quando detectado

#### `WARNING`
- **Descrição**: Alerta genérico
- **Condição**: Várias situações (ex: bateria baixa, GPS fraco, pace muito baixo)
- **Intensidade**: MEDIUM
- **Som sugerido**: Som de alerta genérico
- **Frequência**: Conforme necessário

---

## 3. Estrutura do Evento

Cada evento é um objeto JSON seguindo o schema em `audio_events.schema.json`:

```json
{
  "event": "MONSTER_APPROACHING",
  "distance_meters": 15.5,
  "intensity": "HIGH",
  "message": "O monstro está se aproximando!",
  "metadata": {
    "volume": 0.8,
    "priority": 8
  },
  "timestamp": 1699123456
}
```

---

## 4. Regras de Prioridade

Eventos têm **prioridades** (1-10, sendo 10 a mais alta):

| Prioridade | Eventos |
|------------|---------|
| 10 | `GAME_OVER` |
| 9 | `VICTORY` |
| 8 | `MONSTER_DISTANCE_5M`, `MONSTER_APPROACHING` (CRITICAL) |
| 7 | `USER_TAKING_LEAD`, `MONSTER_DISTANCE_10M` |
| 6 | `OPPONENT_APPROACHING`, `USER_FALLING_BEHIND` |
| 5 | `WARNING` |
| 4 | `ENCOURAGEMENT`, `USER_LEADING` |
| 3 | `PACE_DROP`, `PACE_INCREASE` |

**Regra**: Se um evento de prioridade maior chegar enquanto um de prioridade menor está tocando, o app deve **interromper** o áudio de menor prioridade.

---

## 5. Mapeamento de Áudios

O app mobile deve manter um mapeamento de `event` → arquivo de áudio. Exemplo:

```dart
// Exemplo Flutter
final audioMap = {
  'USER_LEADING': 'sounds/leading.mp3',
  'OPPONENT_APPROACHING': 'sounds/opponent_approaching.mp3',
  'MONSTER_APPROACHING': 'sounds/monster_approach.mp3',
  'MONSTER_DISTANCE_10M': 'sounds/monster_10m.mp3',
  'MONSTER_DISTANCE_5M': 'sounds/monster_5m.mp3',
  'USER_TAKING_LEAD': 'sounds/victory_pass.mp3',
  'USER_FALLING_BEHIND': 'sounds/warning.mp3',
  'GAME_OVER': 'sounds/game_over.mp3',
  'VICTORY': 'sounds/victory.mp3',
  'WARNING': 'sounds/warning.mp3',
  'ENCOURAGEMENT': 'sounds/encouragement_${random(1,5)}.mp3',
  'PACE_DROP': 'sounds/pace_drop.mp3',
  'PACE_INCREASE': 'sounds/pace_increase.mp3',
};
```

---

## 6. Volume e Intensidade

O volume deve ser ajustado conforme a `intensity`:

- **LOW**: 30% do volume máximo
- **MEDIUM**: 60% do volume máximo
- **HIGH**: 85% do volume máximo
- **CRITICAL**: 100% do volume máximo (respeitando limites de segurança)

O app pode permitir que o usuário ajuste o volume geral, mas a **proporção** entre intensidades deve ser mantida.

---

## 7. Sequência de Eventos

### Exemplo: Monstro Aproximando

```
T=0s:   MONSTER_APPROACHING (distance=20m, intensity=HIGH)
T=5s:   MONSTER_APPROACHING (distance=15m, intensity=HIGH)
T=10s:  MONSTER_DISTANCE_10M (distance=10m, intensity=HIGH)
T=12s:  MONSTER_APPROACHING (distance=8m, intensity=CRITICAL)
T=15s:  MONSTER_DISTANCE_5M (distance=5m, intensity=CRITICAL)
T=20s:  GAME_OVER (losing_duration=10s)
```

### Exemplo: Usuário Ultrapassando

```
T=0s:   USER_FALLING_BEHIND (transição para LOSING)
T=30s:  OPPONENT_APPROACHING (distance diminuindo)
T=45s:  USER_TAKING_LEAD (transição para WINNING)
T=46s:  USER_LEADING (nova distância virtual=-10m)
```

---

## 8. Modo Seguro

No **modo seguro** (configuração do usuário), eventos assustadores devem ser desabilitados ou substituídos:

- `MONSTER_APPROACHING` → `OPPONENT_APPROACHING` (sem rugidos)
- `MONSTER_DISTANCE_10M` → `WARNING` genérico
- `MONSTER_DISTANCE_5M` → `WARNING` genérico (mais intenso)
- `GAME_OVER` → `WARNING` genérico + mensagem textual

---

## 9. Testes

### Cenários de Teste

1. **Monstro alcançando**: Verificar sequência de eventos
2. **Usuário ultrapassando**: Verificar transições
3. **Empate técnico**: Verificar que eventos não disparam desnecessariamente
4. **Prioridades**: Verificar interrupção correta
5. **Modo seguro**: Verificar substituição de eventos

---

**Versão**: 1.0  
**Última atualização**: 2024  
**Autor**: Running Game Team

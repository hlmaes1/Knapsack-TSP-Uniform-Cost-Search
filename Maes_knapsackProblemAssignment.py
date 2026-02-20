import random
from math import exp

MAX_TRIALS = 100
MAX_SIDEWAYS = 100

Objects = {'A': (10, 2), 'B': (6, 3), 'C': (4, 8),
           'D': (8, 5), 'E': (9, 5), 'F': (7, 6)}

C = 15
Items = list(Objects.keys())
nObjects = len(Objects)

def Value(state):
    total_weight = 0
    total_value = 0

    for i in range(len(state)):
        if state[i] == 1:
            item = Items[i]
            weight, value = Objects[item]
            total_weight += weight
            total_value += value

    if total_weight > C:
        return -1
    else:
        return total_value

def get_neighbor(state):
    new_state = state.copy()
    i = random.randint(0, len(state) - 1)
    new_state[i] = 1 - new_state[i]
    return new_state

def hill_climbing(state):
    trial = 0
    best_state = state
    best_value = Value(state)

    while trial < MAX_TRIALS:
        neighbor = get_neighbor(best_state)
        neighbor_value = Value(neighbor)

        if neighbor_value > best_value:
            best_state = neighbor
            best_value = neighbor_value
            trial = 0
        else:
            trial += 1

    return best_state

bestValue = -1
bestState = []

for k in range(40):
    state = [random.randrange(2) for _ in range(nObjects)]
    random.shuffle(state)
    state = hill_climbing(state)
    v = Value(state)

    if bestValue < v:
        bestValue = v
        bestState = state

print('best state found:', bestState, bestValue)

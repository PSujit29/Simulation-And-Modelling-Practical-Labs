# Write a program to implement Markov chain to predict weather condition.

import numpy as np
def markov_chain_weather_predictor(transition_matrix, initial_state, days):
    states = ['Sunny', 'Rainy', 'Cloudy']
    state_index = {state: idx for idx, state in enumerate(states)}
    
    current_state = state_index[initial_state]
    weather_sequence = [initial_state]
    
    for _ in range(days):
        next_state = np.random.choice(len(states), p=transition_matrix[current_state])
        weather_sequence.append(states[next_state])
        current_state = next_state
    
    return weather_sequence
def main():
    # Transition matrix (rows sum to 1)
    transition_matrix = [
        [0.6, 0.3, 0.1],
        [0.2, 0.5, 0.3],
        [0.3, 0.3, 0.4]
    ]
    
    


    initial_state = 'Sunny'
    days_to_predict = 10
    
    predicted_weather = markov_chain_weather_predictor(transition_matrix, initial_state, days_to_predict)
    print("Predicted Weather Sequence:", predicted_weather)
if __name__ == "__main__":
    main()

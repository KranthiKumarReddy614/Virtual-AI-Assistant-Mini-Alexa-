## Create AI Concepts and Functions for Rule-based activity recommendation and Simplified perceptron demonstration.
## import the date and time libraries
from datetime import datetime
## Create functions for Rule-based activity recommendation and Simplified perceptron demonstration
def recommend_activity():
    current_hour = datetime.now().hour
    ## define Rule-based activity recommendation based on the time of day
    if 5 <= current_hour < 11:
        activity = ("Good morning! It's a good time ", "for breakfast or planning your day.")
    elif 11 <= current_hour < 16:
        activity = ("It's daytime. Consider focusing ", "on work, study or lunch.")
    elif 16 <= current_hour < 21:
        activity = ("Good evening! You could exercise, ", "take a walk or relax.")
    else:
        activity = ("It's late. Consider winding down ", "and getting some rest.")
    print(f"Assistant: {activity}")
## Create a simplified perceptron demonstration function
def perceptron_demo():
    print("Assistant: this is a simplified untrained perceptron demonstration.")
    print("enter two or three inputs.")
    ## Get Numeric Inputs
    while True:
        raw_values = input("Enter Inputs Seperated by Spaces:" "(e.g. 1.5 -2 0.5):" ).strip()
        try:
            inputs = [float(value) for value in raw_values.split()]
        except ValueError:
            print("Assistant: Please enter numeric values only.")
            continue
        if len(inputs) not in (2,3):
            print("Assistant: Please enter two or three inputs only.")
            continue
        break
    ## Fixed weights and bias for demonstration these values are illustrative but not learned from data
    weights = [0.5, -0.4, 0.8]
    bias = -0.1
    ## Multiply inputs by weights and add bias
    weighted_sum = sum(value * weight for value, weight in zip(inputs, weights))
    ## Add bias to the weighted sum
    total = weighted_sum + bias
    ## Mention Step Activation Function
    if total > bias:
        output = 1
    else:
        output = 0
    ## Display Results
    print(f"Assistant: Inputs: {inputs}")
    print(f"Assistant: Weights: {weights[:len(inputs)]}")
    print(f"Assistant: Bias: {bias}")
    print( f"Assistant: Weighted sum + bias: {total:.3f}")
    print(f"Assistant: Perceptron output: {output}")
    print("Assistant: This illustrates forward propagation; ", "no model was trained.")
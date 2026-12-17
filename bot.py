import random

# Functions that the chatbot can call to help learn Python
def basic_syntax():
    return """
    Python's basic syntax is simple:

    1. Variables: You can create variables without declaring their type, like:
       name = "John"
       age = 30
       
    2. Functions: You can create functions using the `def` keyword:
       def greeting():
           print("Hello, welcome to Python!")
       
    3. Control structures: Conditions and loops, like:
       if age >= 18:
           print("You are an adult.")
       else:
           print("You are a minor.")
    
    4. Lists: Ordered and mutable collections, like:
       fruits = ["apple", "banana", "orange"]
       print(fruits[0])  # prints "apple"
    """

def example_code():
    return """
    Example of code in Python:

    # Calculating the sum of two numbers
    def add(a, b):
        return a + b

    result = add(5, 3)
    print("Sum result:", result)
    """

def concept_functions():
    return """
    Functions in Python allow you to group code that can be reused. To create a function, we use the `def` keyword.

    Example of a function:
    def my_function():
        print("This is a function!")

    To call the function, simply write its name:
    my_function()  # This will print "This is a function!"
    """

# Simple chatbot
def chatbot():
    print("Hello! I'm a chatbot to help you learn Python. How can I assist you?")
    
    while True:
        user_input = input("\nYou: ").lower()
        
        if "syntax" in user_input:
            print(basic_syntax())
        elif "example" in user_input:
            print(example_code())
        elif "function" in user_input:
            print(concept_functions())
        elif "exit" in user_input:
            print("Goodbye! Keep practicing Python!")
            break
        else:
            responses = [
                "Sorry, I didn't understand. Could you rephrase your question?",
                "I'm here to help! What would you like to learn about Python?",
                "Let's keep learning! What would you like to know today?"
            ]
            print(random.choice(responses))

# Start the chatbot
if __name__ == "__main__":
    chatbot()
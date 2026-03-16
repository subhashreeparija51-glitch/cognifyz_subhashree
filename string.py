# Function to reverse a string

def reverse_string(text):
    return text[::-1]   # slicing method

# Taking input from user
user_input = input("Enter a string: ")

# Calling the function
reversed_text = reverse_string(user_input)

# Display result
print("Reversed string:", reversed_text)


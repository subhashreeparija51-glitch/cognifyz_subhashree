# Program to print Fibonacci sequence

def fibonacci(n):

    a = 0
    b = 1

    print("Fibonacci sequence:")

    for i in range(n):
        print(a, end=" ")
        c = a + b
        a = b
        b = c


num = int(input("Enter number of terms: "))
fibonacci(num)


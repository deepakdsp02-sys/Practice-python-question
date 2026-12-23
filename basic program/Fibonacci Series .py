def fibonacci():
    num1, num2 = 0, 1

    n = int(input("Enter number of terms: "))

    print("Fibonacci series:")

    for i in range(n):
        print(num1, end=" ")

        res = num1 + num2
        num1 = num2
        num2 = res

fibonacci()

# Method 2

def fib(term):
    if term <= 1:
        return term
    else:
        return fib(term - 1) + fib(term - 2)


# Change this value to adjust the number of terms in the sequence.
number_of_terms = int(input("Enter the no.:"))
for i in range(number_of_terms):
    print(fib(i))
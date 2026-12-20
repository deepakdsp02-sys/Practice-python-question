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
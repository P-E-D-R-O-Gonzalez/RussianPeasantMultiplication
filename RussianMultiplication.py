# russian multiplication algorithm implementation by Pedro Gonzalez
def half(n):
    numbers = []
    while n >= 1:
        numbers.append(n)
        n = n//2
    return numbers

def cross_out_evens(numbers,doubles):
    for i in range(len(numbers) - 1, -1, -1):
        if numbers[i] % 2 == 0:
            doubles.pop(i)

def russian_multiplication(a, b):
    sign = -1 if (a < 0) ^ (b < 0) else 1
    a, b = abs(a), abs(b)

    halves = half(a)
    doubles = []
    for i in range(0,len(halves)):
        doubles.append(b*(2**i))    

    print("Halves | Doubles: ",end=" \n")
    for i in range(len(halves)):
        print(halves[i],'\t' ,doubles[i], end=" \n")
    cross_out_evens(halves,doubles)
    print("Remaining Doubles: ", doubles)
    print("Result: ", sign * sum(doubles))
    return sign * sum(doubles)

# start of program #
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

russian_multiplication(num1,num2)
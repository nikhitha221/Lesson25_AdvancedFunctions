number1 = [1, 2, 3]
number2 = [4, 5, 6]
result = map(lambda x, y : x+y, number1 , number2)
print("The addition of the two list is: " , list(result))

numbers = [1, 2, 3, 4, 5]
def square(n):
    return n*n
results = list(map(square, numbers))
print("The squared out list is", results)

# def pure(x, y):
#     return x + y

# print(pure(5, 2))

# def impure_add(a, b, lst):
#     lst.append(a)
#     return a + b

# print()

# def apply_twice(func, x):
#     return func(func(x))
# print(apply_twice(lambda v: v+1, 5))  # 7




## THIS IS HIGHER ORDER FUNCTION EXAMPLE

# from typing import Callable

# def add(*args):
#     return sum(args)

# def subtract(*args):
#     if not args:
#         return 0
#     result = args[0]
#     for num in args[1:]:
#         result -= num
#     return result

# def multiply(*args):
#     result = 1
#     for num in args:
#         result *= num
#     return result

# def divide(*args):
#     if not args:
#         return 0
#     result = args[0]
#     for num in args[1:]:
#         if num == 0:
#             return "Error: Division by zero"
#         result /= num
#     return result

# def logic(func: Callable, data=None, *args):
#     if data is not None and isinstance(data, (list, tuple, set)):
#         return func(*data)
#     return func(*args)

# print(logic(add, [5, 3])) 
# print(logic(subtract, [10, 4]))
# print(logic(multiply, None, 5, 3))
# print(logic(divide, None, 10, 2))
# print(logic(divide, [10, 0])) 



def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
print(factorial(5))  # 120
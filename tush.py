# from functools import partial

# def divide(numerator, denominator):
#     return numerator / denominator

# divide_by_2 = partial(divide, denominator=2)
# print(divide_by_2(50))


from functools import lru_cache
@lru_cache(None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
print(fib(10))
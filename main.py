import time
import functools
from typing import Callable, Any

# def time_it(func: Callable) -> Callable:
#     @functools.wraps(func)
#     def wrapper(*args: Any, **kwargs: Any) -> Any:
#         print(f"Calling {func.__name__} with args: {args} and kwargs: {kwargs}")
#         start = time.process_time()     
#         result = func(*args, **kwargs)
#         end = time.process_time()       
#         print(f"{func.__name__} returned {result}")
#         print(f"{func.__name__} took {end - start} seconds to run.")
#         return result
#     return wrapper

# @time_it
# def num(a, b):
#     return a * b

# num(6, 7)

def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonacci()
for _ in range(10):
    print(next(fib))
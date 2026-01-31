from multiprocessing import Pool
import time


# Define the function to run in parallel
def calculate_square(x):
    return x * x

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    
    # Create a pool of 3 processes
    with Pool(processes=3) as pool:
        # Use map() to apply the function to all items
        results = pool.map(calculate_square, numbers)
    print(time.process_time())
    print("Squares:", results)

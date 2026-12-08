
import time

def calculate_time(func):
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print("Execution time:", end - start, "seconds")
        return result

    return wrapper

@calculate_time
def calculate_sum(n):
    total = 0

    for i in range(n):
        total += i

    return total

print("Sum:", calculate_sum(1000000))

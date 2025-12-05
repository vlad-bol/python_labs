import threading
import math
import time

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    limit = int(math.sqrt(n)) + 1
    for i in range(3, limit, 2):
        if n % i == 0:
            return False
    return True

def count_divisors(n):
    if n <= 1:
        return 0
    
    count = 0
    limit = int(math.sqrt(n))
    
    for i in range(2, limit + 1):
        if n % i == 0:
            count += 1
            if i != n // i:
                count += 1
    
    return count

def find_numbers_in_range(start, end, results, lock):
    local_results = []
    
    min_p = int(start ** 0.25)
    max_p = int(end ** 0.25) + 2
    
    for p in range(min_p, max_p + 1):
        n = p ** 4
        if start <= n <= end and is_prime(p):
            if count_divisors(n) == 3:
                local_results.append(n)
    
    with lock:
        results.extend(local_results)

def threading_solution():
    start_range = 10**10
    end_range = 10**11
    
    num_threads = 4
    chunk_size = (end_range - start_range) // num_threads
    
    results = []
    lock = threading.Lock()
    threads = []
    
    start_time = time.time()
    
    for i in range(num_threads):
        thread_start = start_range + i * chunk_size
        thread_end = start_range + (i + 1) * chunk_size if i < num_threads - 1 else end_range
        
        thread = threading.Thread(
            target=find_numbers_in_range,
            args=(thread_start, thread_end, results, lock)
        )
        threads.append(thread)
        thread.start()
    
    for thread in threads:
        thread.join()
    
    end_time = time.time()
    
    results.sort()
    print(f"Threading version found {len(results)} numbers:")
    for num in results:
        p = int(round(num ** 0.25))
        print(f"{num} = {p}⁴, делители: {p}, {p**2}, {p**3}")
    
    print(f"Time: {end_time - start_time:.2f} seconds")
    return results

if __name__ == "__main__":
    threading_solution()

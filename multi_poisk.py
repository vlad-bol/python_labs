import multiprocessing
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

def optimized_multiprocessing_solution():
    start_range = 10**10
    end_range = 10**11
    
    num_processes = multiprocessing.cpu_count()
    
    start_time = time.time()

    min_p = 317
    max_p = 562

    all_primes = []
    for p in range(min_p, max_p + 1):
        if is_prime(p):
            all_primes.append(p)

    prime_chunks = []
    chunk_size = max(1, len(all_primes) // num_processes)
    
    for i in range(num_processes):
        start_idx = i * chunk_size
        end_idx = (i + 1) * chunk_size if i < num_processes - 1 else len(all_primes)
        if start_idx < end_idx:
            prime_chunks.append(all_primes[start_idx:end_idx])

    with multiprocessing.Pool(processes=num_processes) as pool:
        results_lists = pool.map(process_primes_chunk_corrected, prime_chunks)

    results = []
    for result_list in results_lists:
        results.extend(result_list)
    
    end_time = time.time()
    
    results.sort(key=lambda x: x[0])
    print(f"Found {len(results)} numbers:")
    for num, p, divisors in results:
        print(f"{num} = {p}⁴, делители: {divisors[0]}, {divisors[1]}, {divisors[2]}")
    
    print(f"Time: {end_time - start_time:.2f} seconds")
    print(f"Used {num_processes} processes")
    
    return results

def process_primes_chunk_corrected(primes_chunk):
    start_range = 10**10
    end_range = 10**11
    results = []
    
    for p in primes_chunk:
        n = p ** 4
        if start_range <= n <= end_range:
            divisors = [p, p**2, p**3]
            results.append((n, p, divisors))
    return results

if __name__ == "__main__":
    print("===Multiprocessing version===")
    optimized_multiprocessing_solution()

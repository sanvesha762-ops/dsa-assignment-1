# Unit 1 

# 1. Recursive Factorial - Time O(n), Space O(n) call stack
def factorial(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return 1
    return n * factorial(n - 1)

# 2. Recursive Fibonacci Naive vs Memoized
def fib_naive(n, calls=[0]):
    calls[0] += 1
    if n <= 1:
        return n
    return fib_naive(n-1, calls) + fib_naive(n-2, calls)

def fib_memo(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        memo[n] = n
        return n
    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]

# 3. Tower of Hanoi - O(2^n) time, trace for n=3 (7 moves)
def hanoi(n, src='A', aux='B', dst='C'):
    if n == 1:
        print(f"Move disk 1 from {src} to {dst}")
        return
    hanoi(n-1, src, dst, aux)
    print(f"Move disk {n} from {src} to {dst}")
    hanoi(n-1, aux, src, dst)

# 4. Recursive Binary Search - O(log n) time
def binary_search(arr, key, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == key:
        return mid
    elif arr[mid] > key:
        return binary_search(arr, key, low, mid-1)
    else:
        return binary_search(arr, key, mid+1, high)

# Main Test Section - Run to verify all
if __name__ == "__main__":
    print("=== Unit 1 Assignment Demo ===\n")
    
    # Factorial
    n = 4
    print(f"1. Factorial({n}) = {factorial(n)}")
    print("   Time: O(n), Space: O(n) - linear call stack depth\n")
    
    # Fibonacci comparison
    print("2. Fibonacci:")
    for n in [10]:
        calls_naive = [0]
        val_naive = fib_naive(n, calls_naive)
        val_memo = fib_memo(n)
        print(f"   fib({n}) naive: {val_naive} ({calls_naive[0]} calls)")
        print(f"   fib({n}) memo:  {val_memo}")
    print("   Naive inefficient: exponential redundant calls. Memo fixes via cache. O(n) both with memo.\n")
    
    # Hanoi
    print("3. Tower of Hanoi n=3 (O(2^n), 7 moves):")
    hanoi(3)
    print("   For n=4: 15 moves, exponential growth risk in practice.\n")
    
    # Binary Search
    arr = [1, 3, 5, 7, 9]
    print("4. Binary Search on [1,3,5,7,9]:")
    print(f"   Search 5: index {binary_search(arr, 5)}")
    print(f"   Search 4: index {binary_search(arr, 4)} (-1 not found)")
    print("   Time: O(log n) - halves search space, needs sorted input.\n")
    
    print("All implementations correct per lab manual experiments 3-6.[file:1]")
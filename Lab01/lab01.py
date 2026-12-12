#============================================= 
#       PART I
#============================================= 

import sys
print("Python version:", sys.version.split()[0])
print("Hello, algorithms!")


#============================================= 
#       PART IV
#============================================= 

def find_max_v2(list):   
    if len(list) == 0:    #Empty lsit checker
        print("The list should not be empty")
        return

    max_val = list[0]    
    for x in range(1, len(list)):
        if list[x] > max_val:
            max_val = list[x]
    return max_val
find_max_v2([4, 2, 9])

assert find_max_v2([4, 9, 2, 7]) == 9
assert find_max_v2([-5, -2, -9]) == -2
assert find_max_v2([5]) == 5
assert find_max_v2([3, 3, 3]) == 3
assert find_max_v2([4, 3, 2, 1]) == 4


#============================================= 
#       PART V
#============================================= 
def linear_search(A, key):
    checks = 0
    for i in range(len(A)):
        checks += 1
        if A[i] == key:
            return checks, i       
    
    return -1, checks

def binary_search(A, key):
    low = 0 
    high = len(A) - 1
    checks = 0
    
    while low <= high:
        mid = (low + high) // 2
        checks += 1

        if A[mid] == key:       #Checks for the actual key
            return checks, mid
        elif A[mid] < key:      #Cuts the left side 
            low = mid + 1
        else:                   #Cuts the right side 
            high = mid - 1    
    return -1, checks

for n in [10, 100, 1_000, 10_000, 100_000, 1_000_000]:

    A = list(range(n))

    _, lin = linear_search(A, n)
    _, bin_ = binary_search(A, n)

    print(n, lin, bin_)

#============================================= 
#       PART VI
#============================================= 

import time
n = 1_000_000
A = list(range(n))
start = time.perf_counter()
linear_search(A, n)
linear_time = time.perf_counter() - start
start = time.perf_counter()
binary_search(A, n)
binary_time = time.perf_counter() - start
print(f"Linear: {linear_time:.6f} s")
print(f"Binary: {binary_time:.6f} s")
print(f"Binary search was about {linear_time / binary_time:,.0f} times faster")

#============================================= 
#       PART VII
#============================================= 

def find_largest(numbers):
    if not numbers:
        raise ValueError("Cannot find the largest number in an empty list")

    largest = numbers[0]
    for n in numbers[1:]:
        if n > largest:
            largest = n
    return largest


print(find_largest([3, 7, 2, 9, 4]))  # 9

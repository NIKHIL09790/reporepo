# Prime Number & Math Toolkit
# Created for College Project

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_list(limit):
    return [n for n in range(2, limit + 1) if is_prime(n)]

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    seq = [0, 1]
    for i in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq[:n]

# Main Menu
print("=== Prime Number & Math Toolkit ===")
print("1. Check Prime Number")
print("2. Generate Prime Numbers")
print("3. Find GCD")
print("4. Factorial")
print("5. Fibonacci Sequence")

choice = int(input("Enter your choice: "))

if choice == 1:
    num = int(input("Enter a number: "))
    print(f"{num} is Prime." if is_prime(num) else f"{num} is not Prime.")
elif choice == 2:
    limit = int(input("Generate primes up to: "))
    print("Prime Numbers:", prime_list(limit))
elif choice == 3:
    a, b = map(int, input("Enter two numbers: ").split())
    print("GCD:", gcd(a, b))
elif choice == 4:
    n = int(input("Enter number: "))
    print("Factorial:", factorial(n))
elif choice == 5:
    n = int(input("Enter number of terms: "))
    print("Fibonacci Sequence:", fibonacci(n))
else:
    print("Invalid choice!")

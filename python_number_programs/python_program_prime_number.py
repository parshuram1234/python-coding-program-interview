""" Python Program: Check whether a number is Prime or Not.
>>> A Prime Number is a natural number greater than 1 that has exactly two factors: 1 and itself.
Example:
2 → Prime number (factors: 1, 2)
5 → Prime number (factors: 1, 5)
7 → Prime number (factors: 1, 7)
4 → Not a prime number (factors: 1, 2, 4)

Note: 0 and 1 are not prime numbers."""

def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True

num = 17

if is_prime(num):
    print(num, "is a Prime Number")
else:
    print(num, "is Not a Prime Number")
from math import gcd
import random
from random import randint
import sys

def encodeMessage(msg):
    encodedMsg = 0

    for char in msg:
        encodedMsg = encodedMsg << 8
        encodedMsg = encodedMsg ^ ord(char)
    return encodedMsg

def getRandomPrime(primeSize):
    x = randint(1 << (primeSize - 1), (1 << primeSize) - 1)
    while not (isPrime(x)):
        x = randint(1 << (primeSize - 1), (1 << primeSize) - 1) 
    return x
    
def isPrime(n):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    for _ in range(40):
        a = random.randint(2, n - 2)
        if isComposite(a, n):
            return False
    return True

def isComposite(a, n):
    t,d = decompose(n - 1)
    x = pow(a, d, n)
    
    if x == 1 or x == n - 1:
        return False

    for _ in range(t - 1):
        x = pow(x, 2, n)
        if x == n - 1:
            return False
        if x == 1:
            return True
        
    return False

def decompose(n):
    i = 0
    while n & (1 << i) == 0:
        i += 1
    return i, n >> i

def multiplicativeInverse(e, phi):
    return extendedEuclid(e, phi)[1] % phi

def extendedEuclid(a, b):
    if b == 0:
        return a, 1, 0
    else: 
        d2, x2, y2 = extendedEuclid(b, a % b)
        d, x, y = d2, y2, x2 - (a // b) * y2
        return d, x, y
    
def extendedEuclidSteps(e, phi):
    calculations = []
    substitutions = []

    a, b = phi, e

    # Euclidean Division
    while b != 0:
        q = a // b
        r = a % b

        calculations.append(f"{a} = {q} × {b} + {r}")
        a, b = b, r

    gcd_value = a

    # Back Substitution using Extended Euclidean Algorithm
    old_r, r = e, phi
    old_s, s = 1, 0
    old_t, t = 0, 1

    while r != 0:
        q = old_r // r

        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t

    substitutions.append(
        f"{gcd_value} = ({old_s} × {e}) + ({old_t} × {phi})"
    )

    d = old_s % phi

    substitutions.append(f"d = {old_s} mod {phi}")
    substitutions.append(f"d = {d}")

    return d, gcd_value, calculations, substitutions

# Check whether the public exponent is valid
def isValidExponent(e, phi):
    return 1 < e < phi and gcd(e, phi) == 1

# Calculate RSA modulus and Euler's totient
def calculateParameters(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)

    return n, phi

def getKeys(p, q, e):
    n, phi = calculateParameters(p, q)

    if not isValidExponent(e, phi):
        raise ValueError("Invalid public exponent.")
    
    d = multiplicativeInverse(e, phi)
    
    return n, e, d
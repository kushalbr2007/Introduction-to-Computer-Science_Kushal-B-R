#checking primes

def Check_Primes(p):
    if p <= 1:
        return False
    for i in range(2, int(p**0.5) + 1):
        if p % i == 0:
            return False
        else:
            return True

#Fermat's Theorem: a^(p-1) ≡ 1 (mod p) for prime p and integer a not divisible by p

# Solovay-Strassen Primality Test uses the Fermat's Theorem one time to tell if a number is prime or not.
# In This Case we taken in any number a and check if p is a prime by checking if a^(p-1) ≡ 1 (mod p) is true or not.
"""If a^((p-1)/2) = +1 or -1 (mod p) then p is a prime number, otherwise it is composite."""

def Solovay_Strassen(a,p):
    if (a%p) == 0:
        print(f"{p} is not a prime number")
        return False
    elif a**(p-1)%p == 1%p:
        print(f"{p} is probably a prime number")
        return True
    else:

        return False
    

#Miller-Rabin uses Fermat's Theorem multiple times to check if a number is prime or not. 
# In This Case we taken in any number a and check if p is a prime by checking if a^(p-1) ≡ 1 (mod p) is true or not then we see:
"""If a^((p-1)/2^n) = +1  we repeat the same till we get -1 mod p,
if we get -1 mod p then p is a prime number, otherwise it is composite. where n = 1,2,3..."""

def Miller_Rabin(a,p):
    if (a%p) ==0:
        print(f"{p} is not a prime number")
        return False
    elif a**(p-1)%p == 1:
        n = 1
        while n<100:
            if a**((p-1)//(2**n))%p == 1:
                n += 1
            elif a**((p-1)//(2**n))%p == p-1:
                print(f"{p} is probably a prime number")
                return True
            else:
                return False

# Example usage:
a = 56
p = 17
print(Check_Primes(p))
print(Solovay_Strassen(a, p))
print(Miller_Rabin(a, p))
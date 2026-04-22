# LK=e is public, UK = d is private -- Kushal B R

import random


#Helper Function - Greatest Common Divisor
def gcd(a,b):
    while b>0:
        a,b = b, a%b
    return a
# setup
def GenN():
    Prime1 = 73
    Prime2 = 97
    N = Prime1*Prime2
    N_1 = (Prime1-1)*(Prime2-1)
    e = random.randint(2,N_1)
    while gcd(e,N_1) != 1:
        e = random.randint(2,N_1)
    #d = pow(e,-1,N_1)
    return N,e


def LockM(M,e,N):
    Locked_Message = pow(M,e,N)
    return Locked_Message
               
    

def UnlockM(Locked_Message,e):
    Prime1 = 73
    Prime2 = 97
    N = Prime1*Prime2
    N_1 = (Prime1-1)*(Prime2-1)
    d = pow(e,-1,N_1)
    Unlocked_Message = pow(Locked_Message,d,N)
    #print(Unlocked_Message)
    return Unlocked_Message
"""
M = 946
N, e = GenN()
EM = LockM(M,e,N)
print(EM)
DM = UnlockM(EM,e)
print(DM)
"""

p = 8419
q = 6679
n = p*q
print(n)
#create keys
d = 661
phi = (p-1)*(q-1)
e = pow(d,-1,phi)
print(f"p={p}, q={q}, e={e}, d={d}, phi={phi}, n={n}.")


m = 1234
c = pow(m,e,n)
out = pow(c,d,n)
print(f"m={m}, c={c}, decrypted output={out}.")
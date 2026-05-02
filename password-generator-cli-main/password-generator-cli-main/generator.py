import secrets
import string
import math

def calculate_entropy(length, pool_size):
    if pool_size <= 0: # Check to prevent math crash
        return 0
    return round(length * math.log2(pool_size), 2)

def generate_password(length, use_digits, use_special):
    pool = string.ascii_letters
    if use_digits:
        pool += string.digits
    if use_special:
        pool += string.punctuation
    
    password = ''.join(secrets.choice(pool) for _ in range(length))
    entropy = calculate_entropy(length, len(pool))
    return password, entropy

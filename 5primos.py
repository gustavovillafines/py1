def es_primo(n):
    """Verifica si un número es primo"""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def primeros_primos(cantidad):
    """Genera los primeros N números primos"""
    primos = []
    numero = 2
    
    while len(primos) < cantidad:
        if es_primo(numero):
            primos.append(numero)
        numero += 1
    
    return primos


# Uso
primos = primeros_primos(5)
print("Los primeros 5 números primos son:", primos)
import random

def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    password = ""
    for i in range(pass_length):
        password += random.choice(elements)
    return password

def gen_emodji():
    emodji = ["\U0001f600", "\U0001f642", "\U0001F606", "\U0001F923"]
    return random.choice(emodji)

def flip_coin():
    flip = random.randint(0, 1)
    if flip == 0:
        return "CARA"
    else:
        return "CRUZ"

# Línea 28 en adelante:
print("Contraseña generada:")
print(gen_pass(12)) # Esta es la llamada a la función

print("Emoji:")
print(gen_emodji())

print("Moneda:")
print(flip_coin())
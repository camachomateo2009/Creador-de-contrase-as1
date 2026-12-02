import random 
import string 

def generador_contraseña(longitud):
    letras = string.ascii_letters
    numeros = string.digits
    simbolos = string.punctuation

    caracteres = letras + numeros + simbolos
    contraseña= ""

    for i in range(longitud):
        caracter = random.choice(caracteres)
        contraseña += caracter

    return contraseña

print("Generador de Contraseñas")
longitud=int(input("Ingrese la longitud de la contraseña: "))

if longitud >=8:
    resultado = generador_contraseña(longitud)

    print("Contraseña generada:", resultado)
else:
    print("Error: La constraseña debe tener al menos 8 caracteres.")

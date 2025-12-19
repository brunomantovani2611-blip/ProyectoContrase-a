"""
Función contraseñaSegura:
Determina si una contraseña cumple con los requisitos mínimos de seguridad.

Parámetros:
- contrasenia (str): contraseña ingresada por el usuario.

Retorna:
- bool: True si la contraseña es segura, False en caso contrario.
"""

def contraseñaSegura(contrasenia: str) -> bool:
    longitud = len(contrasenia)

    if longitud < 8:
        return False
    else:
        tieneMayuscula = False
        tieneEspecial = False
        tieneDigito = False
        digitos = 0
        i = 0

        while i < longitud:
            c = contrasenia[i]

            if c.isupper():
                tieneMayuscula = True

            if c.isdigit():
                digitos += 1
                if digitos >= 2:
                    tieneDigito = True

            if not c.isalnum():
                tieneEspecial = True

            i += 1

        validado = tieneDigito and tieneEspecial and tieneMayuscula
        return validado

"""
Función contraseñaSegura:
Determina si una contraseña cumple con los requisitos mínimos de seguridad.

Parámetros:
- contrasenia (str): contraseña ingresada por el usuario.

Retorna:
- bool: True si la contraseña es segura, False en caso contrario.
"""

def encriptacion(contrasenia):
    desplazamiento = 3
    i = 0
    contrasenia_desplazada = ""

    while i < len(contrasenia):
        c = contrasenia[i]
        if not c.isalnum():
            contrasenia_desplazada += c
        elif c.islower():
            base = ord('a')
            contrasenia_desplazada += chr((ord(c) - base + desplazamiento) % 26 + base)

        elif c.isupper():
            base = ord('A')
            contrasenia_desplazada += chr((ord(c) - base + desplazamiento) % 26 + base)
            

        i += 1

    return contrasenia_desplazada


"""
Función desencriptacion:
Revierte el cifrado aplicado por la función encriptacion, recuperando
la contraseña original a partir de la contraseña encriptada.

- Desplaza las letras del abecedario hacia la izquierda.
- Mantiene sin cambios los números y caracteres especiales.

Parámetros:
- contrasenia_desplazada (str): contraseña previamente encriptada.

Retorna:
- str: contraseña desencriptada (original).
"""

def desencriptacion(contrasenia_desplazada):
    desplazamiento = 3
    i = 0
    contrasenia_reiniciada = ""

    while i < len(contrasenia_desplazada):
        c = contrasenia_desplazada[i]
        if not c.isalnum():
            contrasenia_reiniciada+= c
        elif c.islower():
            base = ord('a')
            contrasenia_reiniciada += chr((ord(c) - base - desplazamiento) % 26 + base)

        elif c.isupper():
            base = ord('A')
            contrasenia_reiniciada += chr((ord(c) - base - desplazamiento) % 26 + base)
        i += 1

    print(contrasenia_reiniciada)







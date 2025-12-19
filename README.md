PROGRAMA DE VALIDACIÓN Y ENCRIPTACIÓN DE CONTRASEÑAS (PYTHON)

Este proyecto implementa un sistema básico de validación de contraseñas junto con un cifrado y descifrado tipo César, desarrollado en Python como práctica de programación y fundamentos de ciberseguridad.

El objetivo es validar que una contraseña cumpla ciertos criterios de seguridad y, si es válida, encriptarla y luego desencriptarla correctamente, manteniendo intactos números y caracteres especiales.

FUNCIONALIDADES

VALIDACIÓN DE CONTRASEÑA
Una contraseña se considera segura si cumple con:

Mínimo 8 caracteres

Al menos 1 letra mayúscula

Al menos 2 números

Al menos 1 carácter especial

ENCRIPTACIÓN (CIFRADO CÉSAR)

Desplaza las letras 3 posiciones a la derecha

Funciona con letras mayúsculas y minúsculas

No modifica números ni símbolos (@, !, +, etc.)

DESENCRIPTACIÓN

Revierte exactamente la encriptación

Recupera la contraseña original

Mantiene intactos los caracteres no alfabéticos

ESTRUCTURA DEL PROYECTO

ProgramaContraseñas

contrasenia.py (funciones y lógica)

main.py (programa principal)

README.txt (documentación)

DESCRIPCIÓN DE ARCHIVOS

ARCHIVO: contrasenia.py

Contiene toda la lógica del programa:

contraseñaSegura(contrasenia): valida la contraseña

encriptacion(contrasenia): cifra la contraseña

desencriptacion(contrasenia_desplazada): descifra la contraseña

Este archivo no contiene inputs ni ejecución directa, solo funciones reutilizables.

ARCHIVO: main.py

Archivo principal que:

Solicita la contraseña al usuario

Valida si es segura

Encripta la contraseña

La desencripta y muestra el resultado

EJECUCIÓN DEL PROGRAMA

Desde la carpeta del proyecto ejecutar:

python main.py

EJEMPLO DE USO

Entrada del usuario:
Frigo1234@

Salida del programa:
Contraseña segura
Iuljr1234@
Frigo1234@# ProyectoContrase-a

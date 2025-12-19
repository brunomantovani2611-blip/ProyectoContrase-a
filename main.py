from contrasenial import contraseñaSegura, encriptacion, desencriptacion
def main():
    contrasenia = input("Ingrese su contraseña nueva: ")
    if contraseñaSegura(contrasenia):
        print("Contraseña segura ✅")

        contrasenia_desplazada = encriptacion(contrasenia)
        print(contrasenia_desplazada)
        desencriptacion(contrasenia_desplazada)

    else:
        print("Contraseña NO segura ❌")    

if __name__ == "__main__":
    main()
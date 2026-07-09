import os

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar paciente")
    print("2. Buscar paciente")
    print("3. Eliminar paciente")
    print("4. Actualizar estado")
    print("5. Mostrar pacientes")
    print("6. Salir")
    print("=====================================")

def solicitar_opcion():
    while True:
        try:
            opcion = int(input("Elija una opcion (1-6): "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Error: Opcion no valida. Debe ingresar de 1 a 6.")
        except ValueError:
            print("Error: Debe ingresar un numero entero.")

def validar_nombre(texto):
    if texto.strip() == "":
        return False
    return True

def validar_edad(numero):
    if numero > 0:
        return True
    return False

def validar_temperatura(temp):
    if 35.0 <= temp <= 42.0:
        return True
    return False

def agregar_paciente(lista_pacientes):
    print("\n--- AGREGAR PACIENTE ---")
    nom = input("Ingrese el nombre completo del paciente: ")

    if validar_nombre(nom) == False:
        print("Error: El nombre no puede estar vacio ni contener solo espacios.")
        return

    try:
        edad = int(input("Ingrese la edad del paciente: "))
        if validar_edad(edad) == False:
            print("Error: La edad debe ser un numero entero mayor que cero.")
            return

        temp = float(input("Ingrese la temperatura corporal (35.0 - 42.0): "))
        if validar_temperatura(temp) == False:
            print("Error: La temperatura debe estar entre 35.0 y 42.0.")
            return

    except ValueError:
        print("Error: Tipo de dato incorrecto. Ingrese numeros validos.")
        return

    nuevo_paciente = {
        "nombre": nom,
        "edad": edad,
        "temperatura": temp,
        "atendido": False
    }

    lista_pacientes.append(nuevo_paciente)
    print("Paciente registrado exitosamente.")

def buscar_paciente(lista_pacientes, nombre_buscado):
    for i in range(len(lista_pacientes)):
        if lista_pacientes[i]["nombre"].lower() == nombre_buscado.lower():
            return i
    return -1

def actualizar_estado(lista_pacientes):
    for paciente in lista_pacientes:
        if paciente["temperatura"] <= 37.0:
            paciente["atendido"] = True
        else:
            paciente["atendido"] = False

def mostrar_pacientes(lista_pacientes):
    if len(lista_pacientes) == 0:
        print("No hay pacientes registrados en el sistema.")
        return
        
    print("\n=== LISTA DE PACIENTES ===")
    for paciente in lista_pacientes:
        if paciente["atendido"] == True:
            estado_texto = "ATENDIDO"
        else:
            estado_texto = "REQUIERE ATENCION"
            
        print(f"Nombre: {paciente['nombre']}")
        print(f"Edad: {paciente['edad']}")
        print(f"Temperatura: {paciente['temperatura']}")
        print(f"Estado: {estado_texto}")
        print("*********************************************")

lista_pacientes = []
opcion = 0

while opcion != 6:
    os.system("cls")
    mostrar_menu()
    opcion = solicitar_opcion()

    if opcion == 1:
        agregar_paciente(lista_pacientes)
        input("\nPresione Enter para continuar...")

    elif opcion == 2:
        print("\n--- BUSCAR PACIENTE ---")
        nom_buscar = input("Ingrese el nombre del paciente a buscar: ")
        posicion = buscar_paciente(lista_pacientes, nom_buscar)
        
        if posicion != -1:
            p = lista_pacientes[posicion]
            if p["atendido"] == True:
                estado_act = "ATENDIDO"
            else:
                estado_act = "REQUIERE ATENCION"
                
            print(f"\nPaciente encontrado en la posicion: {posicion}")
            print(f"- Nombre: {p['nombre']}")
            print(f"- Edad: {p['edad']}")
            print(f"- Temperatura: {p['temperatura']}")
            print(f"- Estado: {estado_act}")
        else:
            print(f"\nEl paciente '{nom_buscar}' no se encuentra registrado.")
            
        input("\nPresione Enter para continuar...")

    elif opcion == 3:
        print("\n--- ELIMINAR PACIENTE ---")
        nom_eliminar = input("Ingrese el nombre del paciente a eliminar: ")
        posicion = buscar_paciente(lista_pacientes, nom_eliminar)
        
        if posicion != -1:
            lista_pacientes.pop(posicion)
            print("Paciente eliminado correctamente.")
        else:
            print(f"El paciente '{nom_eliminar}' no se encuentra registrado.")
            
        input("\nPresione Enter para continuar...")

    elif opcion == 4:
        actualizar_estado(lista_pacientes)
        print("\nEstados de atencion actualizados segun temperatura.")
        input("\nPresione Enter para continuar...")

    elif opcion == 5:
        actualizar_estado(lista_pacientes)
        mostrar_pacientes(lista_pacientes)
        input("\nPresione Enter para continuar...")

print("\nGracias por usar el sistema. Vuelva Pronto")
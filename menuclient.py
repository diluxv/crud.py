import json
from clientes import Clientes

def crud_clientes(listado, los_clientes):
    while True:
        print("\n --- GESTIÓN DE CLIENTES ---")
        print("1. Agregar")
        print("2. Buscar")
        print("3. Modificar")
        print("4. Borrar")
        print("5. Listar\n")
        print("0. Salir")
        opcion = input("Digite su opción: ")
        if opcion=="1":
            id = input("Id cliente: ")
            nom = input("Nombre: ")
            cup = float(input("Cupo de crédito: "))
            sal = int(input("Saldo: "))
            nuevo_cliente = {"id": id,
                            "nombre": nom,
                            "cupo": cup,
                            "saldo": sal}
            resultado = los_clientes.agregar(nuevo_cliente)
            if resultado==0:
                print("Cliente agregado satisfactoriamente!")
            else:
                print("Id de cliente ya existe!")
        elif opcion=="2":
            id = input("Digite id a buscar: ")
            resultado = los_clientes.buscar(id)
            if resultado==-1:
                print("Cliente no existe!")
            else:
                print(listado[resultado])
        elif opcion=="3":
            id = input("Digite id a modificar: ")
            resultado = los_clientes.buscar(id)
            if resultado>-1:
                nom = input("Nuevo nombre: ")
                cup = float(input("Nuevo cupo de crédito: "))
                sal = int(input("Nuevo saldo: "))
                nuevo_producto = {"id": id,
                                "nombre": nom,
                                "cupo": cup,
                                "saldo": sal}
                los_clientes.modificar(nuevo_producto)
                print("Cliente modificado satisfactoriamente!")
            else:
                print("Cliente no existe!")
        elif opcion=="4":
            id = input("Digite id a borrar: ")
            resultado = los_clientes.buscar(id)
            if resultado>-1:
                los_clientes.borrar(id)
            else:
                print("Cliente no existe!")
        elif opcion=="5":
            los_clientes.listar()
        elif opcion=="0":
            break
        else:
            print("Opción inválida")
import json
from ventas import Ventas

def crud_ventas(listadop, los_productos, listadoc, los_clientes, listadov ,las_ventas):
    while True:
        print("\n --- GESTIÓN DE VENTAS ---")
        print("1. Agregar")
        print("2. Buscar")
        print("3. Listar\n")
        print("0. Salir")

        opcion = input("Digite su opción: ")

        if opcion == "1":
            num = input("Numero de factura: ")
            resultadov = las_ventas.buscar(num)

            if resultadov >-1:
                print("Factura ya existe.")
            else:
                id = input("Identificacion: ")
                resultadoc = los_clientes.buscar(id)
                if resultadoc == -1:
                    print("Cliente no existe. ")
                else:
                    print(listadoc[resultadoc]["nombre"])
                    cod = ["", "", ""]
                    can = [0, 0, 0]
                    for i in range(3):
                        cod[i] = input("Codigo producto: ")
                        if cod[i] == "-1":
                            break
                        resultadop = los_productos.buscar(cod[i])
                        print(listadop[resultadop]["nombre"])
                        can[i] = int(input("Cantidad: "))
                        resultado = los_productos.reducir_stock(cod[i], can[i])
                        if resultado == -1:
                            print("Producto no existe.")
                        elif resultado == -2:
                            print("Stock insuficiente.")
                        elif resultado == 0:   
                            print("Venta realizada.")
                        los_productos.modificar(listadop[resultadop])
            nueva_venta = {"numero":num,"id":id,
                           "codigo1":cod[0],"cantidad1":can[0],
                           "codigo2":cod[1],"cantidad2":can[1],
                           "codigo3":cod[2],"cantidad3":can[2],}
            las_ventas.agregar(nueva_venta)
        elif opcion=="2":
            cod = input("Digite código a buscar: ")
            resultado = los_productos.buscar(cod)
            if resultado==-1:
                print("Producto no existe!")
            else:
                print(listadop[resultado])
        elif opcion=="3":
            cod = input("Digite código a modificar")
            resultado = los_productos.buscar(cod)
            if resultado>-1:
                nom = input("Nuevo nombre: ")
                pre = float(input("Nuevo precio: "))
                sal = int(input("Nuevo saldo: "))
                nuevo_producto = {"codigo": cod,
                                "nombre": nom,
                                "precio": pre,
                                "saldo": sal}
                los_productos.modificar(nuevo_producto)
            else:
                print("Producto no existe!")
        elif opcion=="4":
            cod = input("Digite código a borrar")
            resultado = los_productos.buscar(cod)
            if resultado>-1:
                los_productos.borrar(cod)
            else:
                print("Producto no existe!")
        elif opcion=="5":
            los_productos.listar()
        elif opcion=="0":
            break
        else:
            print("Opción inválida")
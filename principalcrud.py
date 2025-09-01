from menuproduct import *
from menuclient import *
from prinventas import *
import json


try:
    with open("productos.json", "r", encoding="utf-8") as archivp:
        listadop = json.load(archivp)
except FileNotFoundError:
    listadop = []
los_productos = Productos(listadop)

try:
    with open("clientes.json", "r", encoding="utf-8") as archivc:
        listadoc = json.load(archivc)
except FileNotFoundError:
    listadoc = []
los_clientes = Clientes(listadoc)

try:
    with open("ventas.json", "r", encoding="utf-8") as archivv:
        listadov = json.load(archivv)
except FileNotFoundError:
    listadov = []
las_ventas = Ventas(listadov)

while True:
    print("1. Gestionar productos.")
    print("2. Gestionar clientes.")
    print("3. Gestionar ventas.")
    print("4. Salir")

    opcion = input("Ingrese la opcion: ")

    if opcion == "1":
        crud_productos(listadop, los_productos)
    
    elif opcion == "2":
        crud_clientes(listadoc, los_clientes)

    elif opcion == "3":
        crud_ventas(listadop, los_productos, listadoc, los_clientes, listadov, las_ventas)
    
    elif opcion == "4":
        break
        
with open("productos.json", "w", encoding="utf-8") as archivp:
    json.dump(listadop, archivp, indent=4, ensure_ascii=False)

with open("clientes.json", "w", encoding="utf-8") as archivc:
    json.dump(listadoc, archivc, indent=4, ensure_ascii=False)

with open("ventas.json", "w", encoding="utf-8") as archivv:
    json.dump(listadov, archivv, indent=4, ensure_ascii=False)
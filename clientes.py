class Clientes:
     def __init__(self, listado):
         self.listado = listado

     def agregar(self, clientes):
          for cliente in self.listado:
              if cliente["id"] == clientes["Identificacion"]:
                   return 1
          self.listado.append(clientes)
          return 0
    
     def buscar(self, identificacion):
          for index, cliente in enumerate(self.listado):
               if cliente["id"] == identificacion:
                    return index
          return 1
     
     def borrar(self, identificacion):
          for index, cliente in enumerate(self.listado):
               if cliente["id"] == identificacion:
                    del self.listado[index]
                    return 0
          return 1
               
     def modificar(self,clientes):
          pos = self.buscar(clientes["id"])
          self.listado[pos]=clientes
          return 0

     def listar(self):
          print("LISTADO DE CLIENTES")
          for i in range(len(self.listado)):
               print(self.listado[i])
               return 0
          return 1
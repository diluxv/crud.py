class Productos:
    def __init__(self, listado):
        self.listado = listado

    def agregar(self, producto):
        for prod in self.listado:
            if prod["codigo"] == producto["codigo"]:
                return 1  
        self.listado.append(producto)
        return 0  

    def buscar(self, codigo):
        for index, prod in enumerate(self.listado):
            if prod["codigo"] == codigo:
                return index  
        return -1

    def borrar(self, codigo):
        for index, prod in enumerate(self.listado):
            if prod["codigo"] == codigo:
                del self.listado[index]
                return 0  
        return -1
    
    def modificar(self,prod):
        pos = self.buscar(prod["codigo"])
        self.listado[pos]=prod

    def listar(self):
        print("LISTADO DE PRODUCTOS")
        for i in range(len(self.listado)):
            print(self.listado[i])

    def reducir_stock(self, codigo, cantidad):
        pos = self.buscar(codigo)
        if pos == -1:
            return -1   
        if self.listado[pos]["saldo"] < cantidad:
            self.listado[pos]["saldo"] -= cantidad
            return 0
        return -2
    
class Cliente:
    def __init__(self, listado):
        self.lista = listado

    def identificacion(self, clientes):
        for clien in self.lista:
            if clien["Identificacion"] == clientes["Identificacion"]:
                return 1
            self.lista.append(clientes)
            return 0
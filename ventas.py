class Ventas:
    def __init__(self, listado):
        self.listado = listado
    
    def buscar(self, numer):
        posicion = -1
        for i in range(len(self.listado)):
            if self.listado[i]["numero"] == numer:
                posicion = i
                break
        return posicion
    
    def agregar(self, venta):
        posi = self.buscar(venta["numero"])
        if posi == 1:
            self.listado.append(venta)
            return 0
        else:
            return 1
    
    def listar(self):
        print("--- Lista de ventas ---")
        for i in range(len(self.listado)):
            print(self.listado[i])    

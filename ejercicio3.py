# FACTORY METHOD 
from abc import ABC, abstractmethod

class Bebida(ABC):
    @abstractmethod
    def descripcion(self):
        pass
    
    @abstractmethod
    def precio(self):
        pass

class Cafe(Bebida):
    def descripcion(self):
        return "Café"
    
    def precio(self):
        return 2.0

class Te(Bebida):
    def descripcion(self):
        return "Té"
    
    def precio(self):
        return 1.5

class Jugo(Bebida):
    def descripcion(self):
        return "Jugo"
    
    def precio(self):
        return 2.5


class FabricaBebida:
    def crear_bebida(self, tipo):
        if tipo.lower() == "cafe":
            return Cafe()
        elif tipo.lower() == "te":
            return Te()
        elif tipo.lower() == "jugo":
            return Jugo()
        else:
            return None

#  DECORATOR 
class Complemento(Bebida):
    def __init__(self, bebida):
        self.bebida = bebida
    
    @abstractmethod
    def descripcion(self):
        pass
    
    @abstractmethod
    def precio(self):
        pass

class Leche(Complemento):
    def descripcion(self):
        return self.bebida.descripcion() + " con leche"
    
    def precio(self):
        return self.bebida.precio() + 0.5

class Azucar(Complemento):
    def descripcion(self):
        return self.bebida.descripcion() + " con azucar"
    
    def precio(self):
        return self.bebida.precio() + 0.2

class Canela(Complemento):
    def descripcion(self):
        return self.bebida.descripcion() + " con canela"
    
    def precio(self):
        return self.bebida.precio() + 0.3

# OBSERVER 
class Cajero:
    def notificar(self, pedido):
        print(f"¡Cajero! El pedido '{pedido.descripcion()}' está listo. Total: ${pedido.precio():.2f}")

class Pedido:
    def __init__(self):
        self.pedidos = []
        self.observadores = []

    def agregar_observador(self, observador):
        self.observadores.append(observador)
    
    def agregar_pedido(self, bebida):
        self.pedidos.append(bebida)
        for obs in self.observadores:
            obs.notificar(bebida)



fabrica = FabricaBebida()
bebida1 = fabrica.crear_bebida("cafe")
bebida2 = fabrica.crear_bebida("te")


bebida1 = Leche(Azucar(bebida1))
bebida2 = Canela(bebida2)


pedido = Pedido()
cajero = Cajero()
pedido.agregar_observador(cajero)
    
pedido.agregar_pedido(bebida1)
pedido.agregar_pedido(bebida2)

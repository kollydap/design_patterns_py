from abc import ABC, abstractmethod
class Product(ABC):
    @abstractmethod
    def operation(self) -> str:
        pass

class ConcreteProductA(Product):
    def operation(self) -> str:
        return "Result of ConcreteProductA"
    
class ConcreteProductB(Product):
    def operation(self) -> str:
        return "Result of ConcreteProductB"
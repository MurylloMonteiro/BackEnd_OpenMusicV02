from abc import ABC, abstractmethod

class Idatabase(ABC):
    
    @abstractmethod
    def create():
        pass
    
    @abstractmethod
    def get_by_id():
        pass
    
    @abstractmethod
    def update():
        pass
    
    @abstractmethod
    def delete():
        pass
    
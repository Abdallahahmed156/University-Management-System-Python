class Person:
    def __init__(self, id:int, name:str):
        if not isinstance(id, int) or id <= 0:
            raise ValueError("ID must be a positive integer")

        if not name or not name.strip():
            raise ValueError("Name cannot be empty")
           
        self.__id = id
        self.__name = name.strip()

    def get_id(self):
        return self.__id
    
    def get_name(self):
        return self.__name
    
    def display_info(self):
        return f" ID: {self.__id} , Name: {self.__name},"
    
    def get_role(self):
        pass
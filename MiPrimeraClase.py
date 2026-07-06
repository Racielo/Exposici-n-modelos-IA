class persona:

    def __init__(self):
        self.nombre="Angel Raciel"
        self.apellido="Benitez Garcia"
    #def para definir un metodo
    def mimetodo(self):
        print(f'hola {self.nombre}') 
    

if __name__ == '__main__':
    obj=persona()
    print (obj.nombre)
    print (obj.apellido)

    obj.mimetodo()
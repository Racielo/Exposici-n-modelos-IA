if __name__ == "__main__":
        
    a:int
    b:int
    
    a = int(input("Ingrese el valor de a: "))
    b = int(input("Ingrese el valor de b: "))
    
    print (type(a));
    print (type(b));

    if (a > b):
        print (f"El Mayor es {a}")
    else:
        print (f"El Mayor es {b}")
        print ("Gracias por ejecutarme")
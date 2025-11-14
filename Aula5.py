P = int(input("Posição da porta P (0 ou 1): ")) 
R = int(input("Posição da porta R (0 ou 1): ")) 

if P == 0 and R == 0: 
    print("C") 
elif P == 0 and R == 1: 
        print("C") 
elif P == 1 and R == 1: 
        print("A") 
else: 
    print("B") 
  

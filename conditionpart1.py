
#exercice 1
nombre = int(input("Entrez un nombre entier : "))

if nombre % 2 == 0:
    print("Le nombre est pair")
else:
    print("Le nombre est impair")


#exercice 2
temp1 = float(input("Entrez la première température : "))
temp2 = float(input("Entrez la deuxième température : "))
temp3 = float(input("Entrez la troisième température : "))

if temp1 >= temp2 and temp1 >= temp3:
    print("La température la plus élevée est :", temp1)
elif temp2 >= temp1 and temp2 >= temp3:
    print("La température la plus élevée est :", temp2)
else:
    print("La température la plus élevée est :", temp3)


#exercice 3
temp1 = float(input("Entrez la première température : "))

if temp1 <= 0:
    print("Gel")
elif temp1 <= 25 and temp1 > 0:
    print("Normal")
elif temp1 <= 35 and temp1 > 25:
    print("Chaud")
else: 
    print("Canicule")



#exercice 4
batterie = int(input("Entrez le niveau de batterie en pourcentage : "))

if batterie < 0 or batterie > 100:
    print("Valeur invalide")
elif batterie >= 80:
    print("Pleine")
elif batterie >= 30:
    print("Moyenne")
elif batterie >= 10:
    print("Faible")
else:
    print("Critique")
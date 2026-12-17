#exercice 5
temperature = float(input("Qu'elle est la température :")) 
humidite = float(input("Qu'elle est l'humidité :"))

if 19 <= temperature <= 24 and 40 <= humidite <= 60:
    print("La salle est confortable")
if not 19 <= temperature <= 24 and 40 <= humidite <= 60:
    print("La température n'est pas bonne")
if not 40 <= humidite <= 60 and 19 <= temperature <= 24:
    print("L'humidité n'est pas bonne")
if not 40 <= humidite <= 60 and not 19 <= temperature <= 24:
    print("L'humidité et la température ne sont pas bonne")


#exercice 6
année = int(input("Qu'elle est l'année :"))

if ( année % 4 == 0 and not année % 100 == 0 ) or année % 400 == 0 :
    print(f"{année} est bissextile")
else :
    print(f"{année} n'est pas bissextile")
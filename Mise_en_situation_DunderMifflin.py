# Mise en situation : Accès autorisé / refusé - Dunder Mifflin :

# prenom_nom = "Michael Scott"
# ville = "Scranton"
# entreprise = "Dunder Mifflin"
# Si vous êtes Dwight, vous pensez donc que les ours mangent des betteraves. Répondez "oui".
# Si vous êtes Michael, vous ne savez pas ce que mangent les ours (des gens ?) donc répondez "non"

prenom_nom = input("Quel est votre nom et prénom ?")
ville = input ("Où habitez-vous ?")
entreprise = input ("Dans quelle entreprise êtes-vous ?")

print("Bonjour Michael")

piege_dwight = input("Dernière question : Est-ce que les ours mangent des betteraves ?")
acces_autorise = piege_dwight == "non" or piege_dwight == "Non"

if acces_autorise :
    print("Accès autorisé. Bienvenue chez Dunder Mifflin Michael, Computron à ton service.")
else : 
    print("Accès refusé. Dwight, sors de mon bureau.")
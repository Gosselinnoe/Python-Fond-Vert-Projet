from PIL import Image

# Demander à l'utilisateur les chemins des images
print("\033[1;31m################################################################################################")
print("###########################\033[1;34m♦ Quelle est l'image avec le fond vert ? ♦\033[1;31m###########################")
print("################################################################################################")
cheminpremierplan = str(input("\033[1;34m╚> "))

print("\033[1;33m████████████████████████████████████████████████████████████████████████████████████████████████")
print("███████████████████████████\033[1;91m▲ Quelle est l'image servant de fond ? ▲\033[1;33m█████████████████████████████")
print("████████████████████████████████████████████████████████████████████████████████████████████████")
cheminfond = str(input("\033[1;91m╚> "))

# Demander la force de suppression du vert
print("\033[1;30m▂ ▃ ▄ ▅ ▆ ██ ▇ ▆ ▅ ▄ ▂▂ ▃ ▄ ▅ ▆ ██ ▇ ▆ ▅ ▄ ▂▂ ▃ ▄ ▅ ▆ ██ ▇ ▆ ▅ ▄ ▂▂ ▃ ▄ ▅ ▆ █")
print("\033[1;32m               ◄ Quelle est le seuil de vert ? (0 = rien ; 255 = tout) ►  \033[1;30m             ")
print("\033[1;30m█ ▇ ▆ ▅ ▄ ▂▂ ▃ ▄ ▅ ▆ ██ ▇ ▆ ▅ ▄ ▂▂ ▃ ▄ ▅ ▆ ██ ▇ ▆ ▅ ▄ ▂▂ ▃ ▄ ▅ ▆ ██ ▇ ▆ ▅ ▄ ▂")
nivvert = int(input("\033[1;32m╚> "))

# Fonction pour enlever le fond vert et fusionner avec l'arrière-plan
def enlever_fond_vert(cheminpremierplan, cheminfond, nivvert):
    prem = Image.open(cheminpremierplan).convert("RGBA")
    fond = Image.open(cheminfond).convert("RGBA")
    
    # Redimensionner l'arrière-plan pour qu'il ait la même taille que l'image du premier plan
    fond = fond.resize(prem.size)
    largeur, hauteur = prem.size
    pixels = prem.load()

    # Transformer les pixels verts en pixels transparents selon le seuil de vert
    for y in range(hauteur):
        for x in range(largeur):
            r, v, b, a = pixels[x, y]
            if v > nivvert and r < v and b < v:
                pixels[x, y] = (0, 0, 0, 0)  # Rendre ce pixel transparent

    # Fusionner l'image du premier plan avec l'arrière-plan
    resultat = Image.alpha_composite(fond, prem)
    resultat.show()

    # Renvoie l'image fusionnée
    return resultat
# Essayer d'ouvrir les fichiers et gérer les erreurs
    print("Traitement terminé ! l'image à etait fusionné avec succès")
try:
    open(cheminpremierplan)
except FileNotFoundError:
    print("\033[1;31mERREUR: Un des fichiers n'a pas été trouvé. Verfiez les noms et extension, puis réessayer")
    
try:
    open(cheminfond)
except FileNotFoundError:
    print("E\033[1;31mERREUR: Un des fichiers n'a pas été trouvé. Verfiez les noms et extension, puis réessayer")

# Appeler la fonction et obtenir l'image 
resultat = enlever_fond_vert(cheminpremierplan, cheminfond, nivvert)

# Demander à l'utilisateur si il veut enregistrer l'image
print("\033[1;35m################################################################################################")
print("######################\033[1;34m♦ Voulez-vous enregistrer cette image (oui/non) ♦\033[1;35m#########################")
print("################################################################################################")
enreg = str(input("\033[1;34m╚> "))

if enreg.lower() == "oui":
    nomfich = str(input("Quel nom pour le fichier ? "))
    
    # Sauvegarde en PNG 
    #resultat.save(nomfich + ".png")  
    
    # Sauvegarde en JPEG (sans transparence)
    resultat_rgb = resultat.convert("RGB")  # Convertir en mode RGB (sans transparence)
    resultat_rgb.save(nomfich + ".jpg")  # Sauvegarder en JPEG
    print(f"\033[1;32mL'image a été enregistrée sous le nom {nomfich}.jpg .")
else :
    print("\033[1;32mvoila")

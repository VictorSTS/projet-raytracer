class Sphere:
    def __init__(self, centre, rayon, couleur):
        self.centre = centre
        self.rayon = rayon
        self.couleur = couleur

class Scene:
    def __init__(self):
        self.largeur = 600
        self.hauteur = 600
        self.spheres = []

def lire_scene(chemin:str):
    scene = Scene()

    with open(chemin, encoding="utf-8") as fichier:
        for ligne in fichier:
            # on enlève ce qu'il y a après le #
            mots = ligne.split("#")[0].split()
            if len(mots) == 0:
                continue

            nom = mots[0]
            valeurs = [float(mot) for mot in mots[1:]]

            if nom == "image":
                scene.largeur = int(valeurs[0])
                scene.hauteur = int(valeurs[1])

            elif nom == "sphere":
                centre = (valeurs[0], valeurs[1], valeurs[2])
                rayon = valeurs[3]
                couleur = (valeurs[4], valeurs[5], valeurs[6])
                scene.spheres.append(Sphere(centre, rayon, couleur))
                
            else:
                raise ValueError("mot inconnu dans la scène : " + nom)

    # TODO S3 : lire les lumières
    # TODO S6 : messages d'erreur avec le numéro de la ligne
    return scene

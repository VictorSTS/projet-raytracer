import sys
from scene import lire_scene


def direction_pixel(colonne, ligne, largeur, hauteur):
    # (0, 0) au centre de l'image, avec y vers le haut
    x = colonne - largeur / 2
    y = hauteur / 2 - ligne - 1
    # la fenêtre a une largeur de 1 et elle est à une distance de 1
    return (x / largeur, y / largeur, 1)


def couleur_pixel(direction):
    return (0, 0, 0) # wip


def calculer_image(scene):
    pixels = []
    for ligne in range(scene.hauteur):
        for colonne in range(scene.largeur):
            direction = direction_pixel(colonne, ligne, scene.largeur, scene.hauteur)
            pixels.append(couleur_pixel(direction))
    return pixels


def ecrire_ppm(chemin, largeur, hauteur, pixels):
    with open(chemin, "wb") as fichier:
        entete = f"P6\n{largeur} {hauteur}\n255\n"
        fichier.write(entete.encode())
        for couleur in pixels:
            # une couleur doit rester entre 0 et 255 bien entendu
            fichier.write(bytes(max(0, min(255, int(c))) for c in couleur))


def main():
    if len(sys.argv) != 3:
        print("Usage : python raytracer.py scene.txt sortie.ppm")
        return
    scene = lire_scene(sys.argv[1])
    numspheres = len(scene.spheres)
    print(f"{numspheres} sphère{'s' if numspheres > 1 else ''} dans la scène")
    pixels = calculer_image(scene)
    ecrire_ppm(sys.argv[2], scene.largeur, scene.hauteur, pixels)


if __name__ == "__main__":
    main()

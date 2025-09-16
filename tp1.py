"""TP1_Info_ROB_GRP1_ORIEUX_MOUSSAY.ipynb

Original file is located at
    https://colab.research.google.com/drive/1ylWYLkje4qsKArB5VTVY4SYYMAOkV3KH


Module tp1
Implémente un système simple avec terrains, robots, cibles et parcours.

"""


def distance_robuste(c1, c2, c3):
    """
    Calcule une distance robuste à partir de 3 capteurs en éliminant
    les valeurs aberrantes.
    
    Args:
        c1, c2, c3 (float): mesures des capteurs.
    Returns:
        float: distance estimée ou -1 si toutes les mesures sont incohérentes.
    """
    l = sorted([c1, c2, c3])
    liste_valeur_ok = [l[1]]
    if l[0] > 0.5 * l[1]:
        liste_valeur_ok.append(l[0])
    if l[2] < 1.5 * l[1]:
        liste_valeur_ok.append(l[2])
    if len(liste_valeur_ok) == 1:
        return -1
    return (sum(liste_valeur_ok) / len(liste_valeur_ok))


def distance_simple(x1, y1, x2, y2):
    """
    Calcule la distance euclidienne entre deux points.

    Args:
        x1, y1, x2, y2 (float): coordonnées des deux points.
    Returns:
        float: distance entre les deux points.
    """
    return ((x2 - x1)**2 + (y2 - y1)**2)**0.5


def cout_deplacement(x1, y1, x2, y2, terrain):
    """
    Calcule le coût d’un déplacement selon le type de terrain.

    Args:
        x1, y1, x2, y2 (float): coordonnées départ et arrivée.
        terrain (str): type du terrain ('R','H','S','O').
    Returns:
        float: coût du déplacement.
    """
    types = ['R', 'H', 'S', 'O']
    cout = [1, 1.5, 2, 3]
    i = 0
    for m in types:
        if m == terrain:
            return cout[i] * distance_simple(x1, y1, x2, y2)
        i += 1
    return -1


def temps_trajet(x1, y1, x2, y2, terrain):
    """
    Calcule le temps nécessaire pour parcourir une distance
    selon la vitesse définie par le terrain.

    Args:
        x1, y1, x2, y2 (float): coordonnées départ et arrivée.
        terrain (str): type du terrain ('R','H','S','O').
    Returns:
        float: temps du trajet.
    """
    types = ['R', 'H', 'S', 'O']
    vitesse = [2, 1.5, 1, 0.5]
    i = 0
    for m in types:
        if m == terrain:
            return distance_simple(x1, y1, x2, y2) / vitesse[i]
        i += 1
    return -1

class Position:
    """
    Représente une position 2D avec coordonnées x et y.
    """
    def __init__(self, x=0, y=0):
        """Initialise une position avec coordonnées (x,y)."""
        self.x = x
        self.y = y

    def __add__(self, other):
        """Additionne deux positions et renvoie une nouvelle position."""
        return Position(self.x + other.x, self.y + other.y)

    def afficher(self):
        """Affiche la position sous forme (x,y)."""
        print(f"Position(x={self.x}, y={self.y})")

    def distance_vers(self, other):
        """Calcule la distance euclidienne vers une autre position."""
        return distance_simple(self.x,self.y,other.x,other.y)

class Robot():
    """
    Représente un robot mobile dans un plan 2D.
    """
    def __init__(self, position_robot=None):
        """Initialise un robot à une position donnée (par défaut (0,0))."""
        if position_robot is None:
            self.position_robot = Position()
        else:
            self.position_robot = position_robot

    def avancer_droite(self, n):
        """Déplace le robot vers la droite de n unités."""
        self.position_robot.x += n

    def avancer_haut(self, n):
        """Déplace le robot vers le haut de n unités."""
        self.position_robot.y += n

    def afficher(self):
        """Affiche la position actuelle du robot."""
        print(
            f"Robot à position Position(x={
                self.position_robot.x}, y={
                self.position_robot.y})")

    def distance_vers_robot(self, other):
        """Calcule la distance euclidienne vers un autre robot."""
        return distance_simple(
            self.position_robot.x,
            self.position_robot.y,
            other.position_robot.x,
            other.position_robot.y)

    def aller_vers(self, position_cible: Position):
        """Déplace le robot directement vers une position cible."""
        self.avancer_droite(position_cible.x - self.position_robot.x)
        self.avancer_haut(position_cible.y - self.position_robot.y)


class Cible():
    """
    Représente une cible à atteindre par un robot.
    """

    def __init__(
            self,
            position_cible: Position,
            nom_cible: str,
            atteinte=False):
        """Initialise une cible avec sa position et son état (atteinte ou non)."""
        self.position_cible = position_cible
        self.nom_cible = nom_cible
        self.atteinte = atteinte

    def est_atteinte_par(self, robot: Robot):
        """Vérifie si un robot a atteint la cible."""
        return bool(robot.position_robot.x == self.position_cible.x
           and robot.position_robot.y == self.position_cible.y)

    def distance_depuis(self, robot: Robot):
        """Calcule la distance de la cible depuis un robot."""
        return distance_simple(
            robot.position_robot.x,
            robot.position_robot.y,
            self.position_cible.x,
            self.position_cible.y)

    def afficher(self):
        """Affiche la cible et sa position."""
        print(f"Cible {self.nom_cible} à la position {
                self.position_cible.x},{
                self.position_cible.y}")

class Parcours():
    """
    Représente un parcours constitué d’une liste de cibles.
    """
    def __init__(self):
        """Initialise un parcours (vide par défaut)."""
        self.chemin = []

    def ajouter_cible(self, cible: Cible):
        """Ajoute une cible au parcours."""
        self.chemin.append(cible)

    def nombre_cibles(self):
        """Renvoie le nombre de cibles du parcours."""
        return len(self.chemin)

    def cible_suivante(self):
        """Renvoie l’indice de la prochaine cible non atteinte (ou -1 si fini)."""
        for i in range(len(self.chemin)):
            if not self.chemin[i].atteinte:
                return i
        return -1

    def executer_parcours(self, robot):
        """Fait parcourir toutes les cibles au robot."""
        while self.cible_suivante() != -1:
            robot.aller_vers(self.chemin[self.cible_suivante()].position_cible)
            self.chemin[self.cible_suivante()].atteinte = True

    def afficher(self):
        """Affiche toutes les cibles du parcours et leur état."""
        for case in self.chemin:
            case.afficher()
            print("Atteinte") if case.atteinte else print(
                "Non atteinte")


"""# Exercice 6 : Simulation rapide"""


class Terrain():
    """
    Représente un terrain avec un parcours et une liste de robots.
    """
    def __init__(self, parcours: Parcours, liste_robot=[]):
        """Initialise un terrain avec un parcours et une liste de robots."""
        self.liste_robot = liste_robot
        self.parcours = parcours

    def ajouter_robot(self, robot):
        """Ajoute un robot sur le terrain."""
        self.liste_robot.append(robot)

    def definir_parcours(self, parcours):
        """Définit un parcours pour le terrain."""
        self.parcours = parcours

    def lancer_mission(self):
        """Fait exécuter le parcours par tous les robots."""
        for i in range(len(self.liste_robot)):
            self.parcours.executer_parcours(self.liste_robot[i])
            # Pour que tous les robots fassent le parcours
            for case in self.parcours.chemin:
                case.atteinte = False
        # Pour indiquer que tous les robots ont réalisé le parcours
        for case in self.parcours.chemin:
            case.atteinte = True

    def afficher_etat(self):
        """Affiche l’état de chaque robot et des cibles du parcours."""
        for i in range(len(self.liste_robot)):
            self.liste_robot[i].afficher()
            self.parcours.afficher()

def demonstration_complete():
    """
    Démonstration complète :
    - Création d’un terrain et d’un parcours
    - Ajout de cibles et de robots
    - Exécution du parcours
    - Affichage de l’état final
    """

    parcours_mission = Parcours()

    parcours_mission.ajouter_cible(Cible(Position(5, 5), "Cible 1"))
    parcours_mission.ajouter_cible(Cible(Position(10, 0), "Cible 2"))
    parcours_mission.ajouter_cible(Cible(Position(15, 15), "Cible 3"))

    terrain_mission = Terrain(parcours_mission)

    robot_a = Robot(Position(0, 0))
    robot_b = Robot(Position(2, 2))
    terrain_mission.ajouter_robot(robot_a)
    terrain_mission.ajouter_robot(robot_b)

    terrain_mission.lancer_mission()

    terrain_mission.afficher_etat()


if __name__ == "__main__":

    assert temps_trajet(0, 0, 6, 8, 'R') == 5.0  # 10m à 2m/s = 5s
    assert temps_trajet(0, 0, 3, 4, 'S') == 5.0  # 5m à 1m/s = 5s
    assert temps_trajet(0, 0, 0, 1, 'O') == 2.0  # 1m à 0.5m/s = 2s

    # Cas normal : les 3 capteurs sont cohérents
    assert abs(distance_robuste(2.0, 2.1, 1.9) - 2.0) < 0.1
    # Cas avec un capteur défaillant
    assert abs(distance_robuste(2.0, 2.1, 15.0) - 2.05) < 0.1
    # Cas limite : deux capteurs défaillants
    assert abs(distance_robuste(1.0, 15.0, 20.0) - 17.5) < 0.1
    # Cas extreme : tous les capteurs donnent des valeurs incohérentes
    assert distance_robuste(1.0, 15.0, 30.0) == -1  # Signale une erreur

    assert cout_deplacement(0, 0, 5, 0, 'R') == 5.0  # Route horizontale
    # Herbe, distance=5, cout=5*1.5
    assert cout_deplacement(0, 0, 3, 4, 'H') == 7.5
    assert cout_deplacement(0, 0, 0, 2, 'S') == 4.0  # Sable vertical
    assert cout_deplacement(1, 1, 1, 1, 'O') == 0.0  # Pas de mouvement

    pos1 = Position()
    pos2 = Position(3, 4)
    assert pos1.x == 0
    assert pos2.y == 4
    assert pos1.distance_vers(pos2) == 5.0

    robot_default = Robot()
    assert robot_default.position_robot.x == 0 and robot_default.position_robot.y == 0
    robot_default.avancer_droite(3)
    robot_default.avancer_haut(4)
    assert robot_default.position_robot.x == 3
    assert robot_default.position_robot.y == 4

    robot1 = Robot(Position(0, 0))
    robot2 = Robot(Position(3, 4))
    assert robot1.distance_vers_robot(robot2) == 5.0

    robot1.aller_vers(Position(2, 3))
    assert robot1.position_robot.x == 2
    assert robot1.position_robot.y == 3

    cible_sortie = Cible(Position(5, 3), "Sortie")
    robot_test = Robot(Position(2, 1))
    assert not cible_sortie.est_atteinte_par(robot_test)
    assert cible_sortie.distance_depuis(robot_test) == distance_simple(2, 1, 5, 3)
    robot_test.aller_vers(Position(5, 3))
    assert cible_sortie.est_atteinte_par(robot_test)

    parcours = Parcours()
    parcours.ajouter_cible(Cible(Position(2, 0), "Point A"))
    parcours.ajouter_cible(Cible(Position(2, 3), "Point B"))
    parcours.ajouter_cible(Cible(Position(5, 3), "Point C"))
    assert parcours.nombre_cibles() == 3

    robot_parcours = Robot()
    parcours.executer_parcours(robot_parcours)

    derniere_cible = Cible(Position(5, 3), "Point C")
    robot_parcours.aller_vers(derniere_cible.position_cible)
    assert derniere_cible.est_atteinte_par(robot_parcours) is True

    parcours_obj = Parcours()
    parcours_obj.ajouter_cible(Cible(Position(3, 3), "Objectif"))
    terrain_obj = Terrain(parcours_obj)
    robot1 = Robot(Position(0, 0))
    robot2 = Robot(Position(1, 1))
    terrain_obj.ajouter_robot(robot1)
    terrain_obj.ajouter_robot(robot2)
    terrain_obj.lancer_mission()
    terrain_obj.afficher_etat()

    demonstration_complete()

    print("✅ Tous les tests sont passés et la démonstration a été exécutée.")

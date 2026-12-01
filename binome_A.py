import random


# Générer

class Labyrinthe:

    def __init__(self, taille: int, difficulte: int, entree, sortie):
        self.taille = taille
        self.difficulte = difficulte
        #les bords c'est les endroits possibles ou on peu commencer et finir
        bords = [k for k in range(0, taille)]
        bords.extend(k for k in range(0, taille**2, taille))
        bords.extend(k for k in range(taille - 1, taille**2, taille))
        bords.extend(k for k in range(taille * (taille - 1), taille**2))
        bords = list(set(bords))  # enlever les doublons

        # Verifier si la sortie est sur le bord
        if sortie[0] not in bords and sortie[1] not in bords:
            raise ValueError("La sortie doit etre sur les bords")
        self.sortie = sortie

        # Verifier si l'entree est sur le bord
        if entree[0] not in bords and entree[1] not in bords:
            raise ValueError("L'entree doit etre sur les bords")
        self.entree = entree

    def _cree_vide(self):
        n = self.taille
        matrice = []
        # Créer un carré sans murs (matrice d'adjacence n² x n²)
        for i in range(n**2):
            ligne = []
            for j in range(n**2):
                ligne.append(0)
            matrice.append(ligne)
        return matrice
        

    def _chemin_aleatoire(self, debut, fin, longueur = None, visites = None):
        # cree un chemin aleatoire entre debut et fin
        trajet = [debut]
        if longueur == None:
            longueur = self.taille**2
        if visites == None:
            visites = [debut]
        directions = ["haut", "bas", "gauche", "droite"]
        tentes = set()

        while fin not in trajet and len(trajet) <= longueur:
            mouvement = random.choice(directions)
            tentes.add(mouvement)

            if mouvement == 'haut':
                case_pro = (trajet[-1][0], trajet[-1][1]-1)
            elif mouvement == 'bas':
                case_pro = (trajet[-1][0], trajet[-1][1]+1)
            elif mouvement == 'gauche':
                case_pro = (trajet[-1][0]-1, trajet[-1][1])
            elif mouvement == 'droite':
                case_pro = (trajet[-1][0]+1, trajet[-1][1])

            if case_pro not in visites and 0 <= case_pro[0] <= self.taille-1 and 0 <= case_pro[1] <= self.taille-1:
                trajet.append(case_pro)
                visites.append(case_pro)
                tentes.clear()
            elif len(tentes) == 4 and len(trajet) > 1:
                trajet.pop()
                tentes.clear()

        return trajet

            

        # creer des branches depuis l'entree selon la difficulte
    def _branches_en_cordonee(self):
        bon_chemin = self._chemin_aleatoire(self.entree, self.sortie)
        branches = [bon_chemin]
        case_traitee = list(bon_chemin)  
        difficulte = self.difficulte

        while len(case_traitee) < self.taille**2:
            case_restant = self.taille**2 - len(case_traitee)
            debut = random.choice(case_traitee)
            longueur = max(1, case_restant // difficulte)
            
            new_branche = self._chemin_aleatoire(debut, None, longueur, case_traitee)
            
            if len(new_branche) > 1:
                case_traitee.extend(new_branche[1:])  
                branches.append(new_branche)

        return branches


    def _branches(self, branches_en_cordonee):
        sommets = []
        for branche in branches_en_cordonee:
            sommets.append([])
            for case in branche:
                sommets[-1].append(case[0] + (case[1]*self.taille))
        return sommets


    def _arretes(self, branches):
        arretes = []
        for branche in branches:
            for i in range(len(branche)-1):
                arretes.append((branche[i], branche[i+1]))
        return arretes


    def matrice(self):
        branches = self._branches_en_cordonee()
        sommets = self._branches(branches)
        arretes = self._arretes(sommets)

        matrice = self._cree_vide()
        for arrete in arretes:
            matrice[arrete[0]][arrete[1]] = 1
            matrice[arrete[1]][arrete[0]] = 1
        return matrice


    def __str__(self):
        pass

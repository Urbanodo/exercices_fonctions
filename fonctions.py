# -*- coding: utf-8 -*-

# =============================
# Fonctions de manipulation de chaînes
# =============================

def inverser_chaine(chaine):
    return chaine[::-1]

def compter_caracteres(chaine):
    return len(chaine)

def majuscules_mots(phrase):
    return " ".join(mot.capitalize() for mot in phrase.split())


# =============================
# Fonctions de tableau
# =============================

def trouver_max(tab):
    return max(tab)

def trouver_min(tab):
    return min(tab)

def somme_tableau(tab):
    return sum(tab)

def filtrer_tableau(tab, condition):
    return [x for x in tab if condition(x)]


# =============================
# Fonctions mathématiques
# =============================

def factorielle(n):
    if n < 0:
        return None
    resultat = 1
    for i in range(1, n+1):
        resultat *= i
    return resultat

def est_premier(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def fibonacci(n):
    suite = [0, 1]
    for i in range(2, n):
        suite.append(suite[i-1] + suite[i-2])
    return suite[:n]


# =============================
# Tests rapides
# =============================

if __name__ == "__main__":
    print("Inverse de 'bonjour' :", inverser_chaine("bonjour"))
    print("Nombre de caractères dans 'bonjour' :", compter_caracteres("bonjour"))
    print("Mettre en majuscule : ", majuscules_mots("je vais réussir"))

    tableau = [1, 25, 6, 8, 28, 12, 16, 7, 22]
    print("Maximum :", trouver_max(tableau))
    print("Minimum :", trouver_min(tableau))
    print("Somme :", somme_tableau(tableau))
    print("Filtrer (> 10) :", filtrer_tableau(tableau, lambda x: x > 10))

    print("Factorielle de 20 :", factorielle(20))
    print("19 est premier ? :", est_premier(19))
    print("20 est premier ? :", est_premier(20))
    print("Suite de Fibonacci (10 termes) :", fibonacci(10))

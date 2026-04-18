def moyenne(liste):
    if len(liste) == 0:
        return 0
    return sum(liste) / len(liste)

def maximum(liste):
    if len(liste) == 0:
        return None
    return max(liste)

def minimum(liste):
    if len(liste) == 0:
        return None
    return min(liste)

def somme_des_carres(liste):
    return sum(x**2 for x in liste)


# liste = [1, 2, 3, 4, 5]
# resultat = stat(liste)
# print(resultat)
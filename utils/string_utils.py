def chaine_de_caracteres_inverse(chaine):
    for i in range(len(chaine)):
        if not isinstance(chaine[i], str):
            return "La chaîne doit contenir uniquement des caractères"
    return chaine[::-1]


def chaine_de_caracteres_nombre_de_mots(chaine):
    for i in range(len(chaine)):
        if not isinstance(chaine[i], str):
            return "La chaîne doit contenir uniquement des caractères"
    return len(chaine.split())


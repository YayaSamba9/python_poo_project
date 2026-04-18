def addition(val1, val2):
    """Retourne la somme de val1 et val2"""
    return val1 + val2
    
    
def soustraction(val1, val2):
    """Retourne la différence entre val1 et val2"""
    return val1 - val2

def multiplication(val1, val2):
    """Retourne le produit de val1 et val2"""
    return val1 * val2

def division(val1, val2):
    """Retourne le quotient de val1 et val2"""
    if val2 == 0:
        return "Erreur : division par zéro"
    return val1 / val2


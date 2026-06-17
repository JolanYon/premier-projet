def moyenne(nombres):
    """Retourne la moyenne d'une liste de nombres."""
    if not nombres:
        raise ValueError("La liste ne peut pas etre vide")
    return sum(nombres) / len(nombres)


def maximum(nombres):
    """Retourne le plus grand élément d'une liste."""
    if not nombres:
        raise ValueError("La liste ne peut pas etre vide")
    return max(nombres)


def minimum(nombres):
    """Retourne le plus petit élément d'une liste."""
    if not nombres:
        raise ValueError("La liste ne peut pas etre vide")
    return min(nombres)

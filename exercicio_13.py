'''Ordenação: Escreva um programa que ordene uma lista de números em ordem crescente ou
decrescente, dependendo do argumento passado para a função.'''

def ordenar(lista, ordem="crescente"):
    if ordem == "crescente":
        return sorted(lista)
    if ordem == "decrescente":
        return sorted(lista, reverse=True)
    raise ValueError("Use 'crescente' ou 'decrescente'.")


lista = [10, 5, 7, 23, 14, 8]
print("Lista em ordem crescente:", ordenar(lista, "crescente"))
print("Lista em ordem decrescente:", ordenar(lista, "decrescente"))

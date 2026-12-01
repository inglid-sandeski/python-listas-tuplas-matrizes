'''Escreva um programa que ordene uma lista de números de forma que os elementos se alternem entre
o maior e o menor valor. Por exemplo, a lista [1, 3, 5, 7, 9, 2, 4, 6, 8] se tornaria [9, 1, 8, 2, 7, 3, 6, 4,
5].'''

lista = [1, 3, 5, 7, 9, 2, 4, 6, 8]
lista_ordenada = sorted(lista, reverse=True)  # do maior para o menor

lista_intercalada = []
inicio, fim = 0, len(lista_ordenada) - 1
while inicio <= fim:
    lista_intercalada.append(lista_ordenada[inicio])  # maior restante
    if inicio != fim:
        lista_intercalada.append(lista_ordenada[fim])  # menor restante
    inicio += 1
    fim -= 1

print(lista_intercalada)  # [9, 1, 8, 2, 7, 3, 6, 4, 5]

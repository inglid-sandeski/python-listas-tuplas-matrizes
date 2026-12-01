'''Elementos Únicos: Crie um algoritmo que retorne uma lista com os elementos que aparecem em apenas
uma das duas listas passadas como argumento.'''

import random

tamanho = 10
lista1 = [random.randint(0, 100) for _ in range(tamanho)]
lista2 = [random.randint(0, 100) for _ in range(tamanho)]

# elementos que estão em apenas uma das listas (sem repetir)
unicos = []
for n in lista1 + lista2:
    if (n in lista1) != (n in lista2) and n not in unicos:
        unicos.append(n)

print("Lista 1:", lista1)
print("Lista 2:", lista2)
print("Elementos que aparecem em apenas uma das listas:", unicos)

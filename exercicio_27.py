'''Desenvolva um programa que calcule a soma dos elementos das diagonais principal e secundária de
uma matriz.'''

import random

tamanho = int(input("Digite o tamanho da matriz (NxN): "))
matriz = [[random.randint(1, 9) for _ in range(tamanho)] for _ in range(tamanho)]

print("Matriz:")
for linha in matriz:
    print(" ".join(map(str, linha)))

diagonal_principal = sum(matriz[i][i] for i in range(tamanho))
diagonal_secundaria = sum(matriz[i][tamanho - 1 - i] for i in range(tamanho))

print(f"Soma da diagonal principal: {diagonal_principal}")
print(f"Soma da diagonal secundária: {diagonal_secundaria}")

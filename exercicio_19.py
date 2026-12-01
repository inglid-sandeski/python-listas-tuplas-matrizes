'''Escreva um programa que ordene uma lista de números de forma que os números pares fiquem antes
dos números ímpares, mantendo a ordem original dentro de cada grupo.'''

numeros = [7, 3, 8, 4, 6, 1, 5, 2, 9]

pares = [n for n in numeros if n % 2 == 0]
impares = [n for n in numeros if n % 2 != 0]
numeros_ordenados = pares + impares

print(numeros_ordenados)  # [8, 4, 6, 2, 7, 3, 1, 5, 9]

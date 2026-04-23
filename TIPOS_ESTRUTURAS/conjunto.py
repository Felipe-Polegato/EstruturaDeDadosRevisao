# CONJUNTO

conjunto_a = {1, 2, 3, 4}
conjunto_b = {3, 4, 5, 6}

# UNIAO (juntar os dois conjuntos)
uniao = conjunto_a | conjunto_b
print("União:", uniao)

# INTERSECÇÃO (elementos em comum)
interseccao = conjunto_a & conjunto_b
print("Intersecção:", interseccao)

# DIFERENÇA (elementos em A mas não em B)
diferenca = conjunto_a - conjunto_b
print("Diferença:", diferenca)

# DIFERENÇA SIMÉTRICA (elementos em A ou B, mas não em ambos)
diferenca_simetrica = conjunto_a ^ conjunto_b
print("Diferença Simétrica:", diferenca_simetrica)
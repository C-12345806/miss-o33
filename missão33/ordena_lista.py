lista = []

# Preenchendo a lista com 10 elementos
for i in range(10):
    numero = int(input(f"Digite o {i+1}º número: "))
    lista.append(numero)

# Ordenando em ordem crescente
lista_crescente = sorted(lista)

# Invertendo a ordem (decrescente)
lista_decrescente = list(reversed(lista_crescente))

# Exibindo os resultados
print("\nLista original:")
print(lista)

print("\nLista em ordem crescente:")
print(lista_crescente)

print("\nLista em ordem decrescente:")
print(lista_decrescente)
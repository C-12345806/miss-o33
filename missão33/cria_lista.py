lista = []
for i in range(5):
    valor = int(input("Digite um valor:"))
    lista.append(valor)
    
    for i in range(5):
        valor = int(input(f"\nDigite o novo valor:"))
posicao = int(input("Digite a posição para inserir (0 até tamanho da lista): "))
if posicao >= 0 and posicao <= len(lista):
    lista.insert(posicao, valor)
else:
    print("Posição inváliada! Tente novamente.")
    print("\nLista final:")
    print(lista)
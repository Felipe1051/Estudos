import os
os.system("cls")

lista = [22.50, 11, 7.25, 15, 20, 18.99]

somaLista = 0

for numero in lista:
    somaLista = somaLista + numero

#print(f"O valor da lista é igual a {somaLista}")

quantidade = len(lista)
#print(f"A lista tem {quantidade} números")


# salvar informações em um arquivo txt

with open('log.txt', 'w', encoding= 'utf-8') as arquivo:
    arquivo.write(f"O valor da lista é igual a {somaLista} \n A lista tem {quantidade} números")
print("Arquivo criado com sucesso")
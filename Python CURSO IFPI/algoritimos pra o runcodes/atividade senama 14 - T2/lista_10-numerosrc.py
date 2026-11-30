'''Escreva um programa que leia 10 números inteiros e os armazene em uma lista. Imprima a lista, o maior
elemento e a posição que ele se encontra.'''

def receber_dados():
    return int(input(''))

def montar_lista():
    lista = []
    for num in range(10):
        numeros = receber_dados()
        lista.append(numeros)
    
    return lista

def main():
    lista = montar_lista()
    print(lista)
    print(max(lista))
    print(lista.index(max(lista)))

if __name__ == '__main__':
    main()
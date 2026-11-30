'''Escreva um programa que leia 10 números inteiros e os armazene em uma lista. Imprima a lista, o maior
elemento e a posição que ele se encontra.'''

def receber_dados():
    return int(input('Digite um numero: '))

def montar_lista():
    lista = []
    for num in range(10):
        numeros = receber_dados()
        lista.append(numeros)
    
    return lista

def main():
    lista = montar_lista()
    print(f'A lista é: {lista}')
    print(f'O maior número da lista é: {max(lista)}')
    print(f'A posição do maior elemento da lista é: {lista.index(max(lista))}')

if __name__ == '__main__':
    main()
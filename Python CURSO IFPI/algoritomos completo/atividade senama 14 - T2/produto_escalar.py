def receber_dados():
    return int(input('Digite um número: '))

def montar_lista():
    lista_A = []
    lista_B = []
    for num in range(10):
        numeros = receber_dados()
        if num < 5:
            lista_A.append(numeros)
        else:
            lista_B.append(numeros)
    
    return lista_A, lista_B

def produto_escalar(lista_A, lista_B):
    produto = 0
    for indice, numero in enumerate(lista_A):
        produto += (numero * lista_B[indice])
        
    
    return produto

def apresentar_lista_produto(lista_A,lista_B, lista_produto):
    for indice, numero in enumerate(lista_A):
        print(f'({numero} x {lista_B[indice]})', end='')
        print(end= f' = {lista_produto}' if indice == len(lista_A) - 1 else ' + ')
        

def main():
    lista_A, lista_B = montar_lista()
    produto = produto_escalar(lista_A, lista_B)
    print(lista_A)
    print(lista_B)
    apresentar_lista_produto(lista_A, lista_B, produto)

if __name__ == '__main__':
    main()
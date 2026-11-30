def receber_dados():
    return int(input(''))

def montar_lista():
    lista = []
    for num in range(10):
        numeros = receber_dados()
        lista.append(numeros)
    
    return lista

def quantiade_negativos(lista):
    cont = 0
    for numeros in lista:
        if numeros < 0:
            cont += 1
            
    return cont

def soma_de_positivos(lista):
    soma = 0
    for numeros in lista:
        if numeros > 0:
            soma += numeros 
    return soma

def main():
    lista = montar_lista()
    quantiade_de_negativos = quantiade_negativos(lista)
    soma_positivos = soma_de_positivos(lista)
    print(lista)
    print(quantiade_de_negativos)
    print(soma_positivos)


if __name__ == '__main__':
    main()
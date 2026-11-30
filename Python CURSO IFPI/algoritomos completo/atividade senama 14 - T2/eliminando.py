def receber_dados():
    return int(input('Digite um numero: '))

def montar_lista():
    lista = []
    for num in range(20):
        numeros = receber_dados()
        lista.append(numeros)
    
    return lista

def lista_atualizada(lista):
    nova_lista = []
    for numero in lista:
        if numero not in nova_lista:
            nova_lista.append(numero)
    
    return nova_lista

def main():
    lista = montar_lista()
    nova_lista = lista_atualizada(lista)
    print(f'A nova lista é: {nova_lista}')
    
if __name__ == '__main__':
    main()
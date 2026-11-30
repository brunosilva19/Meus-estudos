def receber_dados():
    return int(input('Digite um número: '))


def montar_lista():
    lista_A = []
    lista_B = []

    for num in range(20):
        numeros = receber_dados()
        if num < 10:
            lista_A.append(numeros)
        else:
            lista_B.append(numeros)

    return lista_A, lista_B


def criar_uniao(lista_A, lista_B):
    lista_uniao = []

    for elemento in lista_A + lista_B:
        if elemento not in lista_uniao:
            lista_uniao.append(elemento)

    return lista_uniao


def main():
    lista_A, lista_B = montar_lista()
    lista_uniao = criar_uniao(lista_A, lista_B)

    print(f'Lista A: {lista_A}')
    print(f'Lista B: {lista_B}')
    print(f'União: {lista_uniao}')


if __name__ == '__main__':
    main()
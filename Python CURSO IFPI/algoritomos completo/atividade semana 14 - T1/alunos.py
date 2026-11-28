'''Foram anotados nomes, idades e alturas de 30 alunos. Faça um programa que determine quais
alunos com mais de 13 anos possuem altura inferior à média de altura dos alunos. Considerar a
altura arredondando para duas casas decimais.'''
def receber_dados():
    nomes_alunos = input('Qual o nome do aluno: ')
    idades_alunos = int(input('Qual a idade do aluno: '))
    altura_alunos = float(input('Qual a altura do aluno: '))
    
    return nomes_alunos, idades_alunos, altura_alunos

def montar_lista():
    lista_nomes = []
    lista_idade = []
    lista_altura = []
    
    for c in range(30):
        nomes_alunos ,idades_alunos, altura_alunos = receber_dados()
        lista_nomes.append(nomes_alunos)
        lista_idade.append(idades_alunos)
        lista_altura.append(round(altura_alunos,2))
    
    return lista_nomes, lista_idade, lista_altura

def media_turma(lista_altura):
    return sum(lista_altura) / len(lista_altura)

def altura_inferior_media(lista_nomes, lista_idade, lista_altura):
    lista_nome_inferior_media = []
    lista_altura_inferior_media = []
    media = round(media_turma(lista_altura), 2)
    for indice, altura in enumerate(lista_altura):
        if altura < media and lista_idade[indice] > 13:
            lista_nome_inferior_media.append(lista_nomes[indice])
            lista_altura_inferior_media.append(lista_altura[indice])
            
    return lista_nome_inferior_media, lista_altura_inferior_media

def mostrar_alunos(lista_de_nomes,lista_de_alturas):
    print('MAIORES DE 13 ANOS COM ALTURA ABAIXO DA MÉDIA')
    for index,nomes in enumerate(lista_de_nomes):
        print(f'{nomes} ------------ {lista_de_alturas[index]}')

def main():
    lista_nome,lista_idade,lista_altura = montar_lista()
    lista_nome_inferior_media, lista_altura_inferior_media = altura_inferior_media(lista_nome,lista_idade,lista_altura)
    mostrar_alunos(lista_nome_inferior_media,lista_altura_inferior_media)


if __name__ == '__main__':
    main()
#Criando uma biblioteca

# Aqui tive que procurar como colocava o Livros.txt na pasta correta pois ele estava 'nascendo'
# na pasta errada
from pathlib import Path

pasta_projeto = Path(__file__).parent
caminho_livros = pasta_projeto / 'Livros.txt'
biblioteca = []

def linhas(tamanho, cor):
    '''
    Funcionalidade para atribuir cores as linhas
    tamanho (int): exibe 'tamanho' vezes linhas
    cores (int): recebe uma das cores do Python entre 30-39

    '''
    print(f'\033[{cor}m~\033[m'*tamanho)

def leiaint(msg):
    while True:
        try:
            entrada = input(msg)
            if entrada == '':
                print('\033[31mO usuário preferiu não digitar o número inteiro.\033[m')
                return 0
            n = int(entrada)
            return n
        except (ValueError, TypeError):
            print('\033[31mERRO! Digite um número inteiro válido.\033[m')
        except KeyboardInterrupt:
            return 8
        except EOFError:
            return 8

def leiastr(msg):
    while True:
        try:
            entrada = input(msg)
            if entrada == '':
                print('\033[31mO usuário preferiu não digitar o texto str.\033[m')
                entrada = input('Digite o título do livro')
                return entrada
            n = str(entrada)
            return n
        except (ValueError, TypeError):
            print('\033[31mERRO! Digite um valor em texto válido.\033[m')

def pesquisar_livro(busca):
    busca = input(busca)
    encontrado = False
    for livro in biblioteca:
        if busca.lower() in livro.titulo.lower():
            print('O livro foi encontrado!')
            print(f'ID: {livro.id} | Título: {livro.titulo}')
            encontrado = True
    if not encontrado:
        print('Livro não encontrado')

class Livro:
    def __init__(self, id, titulo, autor, ano):
        self.titulo = titulo
        self.id = id
        self.autor = autor
        self.ano = ano
        self.status = 'Disponível'

    def __str__(self):
        return f"ID: {self.id} | {self.titulo.ljust(20)} | Autor: {self.autor} | Status: {self.status}"
    


while True:
    linhas(40, 33)
    print('BIBLIOTECA PYTHON'.center(40))
    linhas(40, 33)
    print('\033[33m1\033[m - \033[36mConsultar livros disponíveis\033[m')
    print('\033[33m2\033[m - \033[36mPesquisar um livro\033[m')
    print('\033[33m3\033[m - \033[36mCadastrar novo livro\033[m')
    print('\033[33m4\033[m - \033[36mRealizar novo empréstimo\033[m')
    print('\033[33m5\033[m - \033[36mDevolver livro\033[m')
    print('\033[33m6\033[m - \033[36mCadastrar Usuário\033[m')
    print('\033[33m7\033[m - \033[36mConsultar situação do Usuário\033[m')
    print('\033[33m8\033[m - \033[36mSair\033[m')
    escolha = leiaint('\033[32mSua opção: \033[m')
    if escolha == 1:
        with open(caminho_livros, 'r') as arquivo:
            conteudo = arquivo.read()
            if conteudo.strip() == '':
                print('\033[31mO arquivo está vazio!\033[m')
            else:
                print(conteudo)
    if escolha == 2:
        pesquisar_livro('Que livro deseja: ')
    elif escolha == 3:
        titulo_livro = leiastr('Título: ')
        id_livro = leiaint('ID para o livro: ')
        autor_livro = leiastr('Autor: ')
        ano_livro = leiaint('Ano de lançamento: ')
        novo_livro = Livro(id_livro, titulo_livro, autor_livro, ano_livro)
        with open(caminho_livros, 'a') as arquivo:
            arquivo.write(f"ID: {novo_livro.id} | {novo_livro.titulo.ljust(20)} | Autor: {novo_livro.autor} | Ano: {novo_livro.ano} | Status: {novo_livro.status}\n")
        biblioteca.append(novo_livro)
    elif escolha == 8:
        break
print('Obrigado por utilizar a biblioteca!')

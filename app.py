import os
restaurantes = [{'nome': 'Os fogaças', 'categoria': 'Italiana', 'ativo': True},
                {'nome': 'Sabor do Brasil', 'categoria': 'Brasileira', 'ativo': False},
                {'nome': 'Delicias da Aline', 'categoria': 'Doces', 'ativo': True}]

def exibir_nome_do_programa():
    print('𝓢𝓪𝓫𝓸𝓻 𝓮𝔁𝓹𝓻𝓮𝓼𝓼\n')

def exibir_menu():
    '''Essa função exibe o menu de opções ao usuário.'''
    print('1. Cadastrar restaurante')
    print('2. listar restaurantes')
    print('3. Ativar restaurante')
    print('4. Sair\n')

def finalizar_app():
   '''Essa função finaliza o programa.'''
   exibir_subtitulo('Finalizando o programa')

def voltar_ao_menu_principal():
    '''Essa função exibe uma mensagem para voltar ao menu principal.'''
    input('\nPressione alguma tecla para voltar ao menu principal. ')
    main()

def opcao_invalida():
    '''Essa função exibe uma mensagem de opção inválida.'''
    print('Opção inválida!\n')
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    '''Essa função exibe um subtitulo para o usuário.'''
    os.system('cls')
    print(texto)

def cadastrar_novo_restaurante():
    '''Essa função cadastra um novo restaurante.'''
    
    exibir_subtitulo('Cadastrar novo restaurante')

    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria_do_restaurante = input(f'Digite a categoria do restaurante {nome_do_restaurante}: ')
    dados_do_restaurante = {'nome': nome_do_restaurante, 'categoria': categoria_do_restaurante, 'ativo':False}
    restaurantes.append(dados_do_restaurante)

    print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso!\n')
    voltar_ao_menu_principal()

def listar_restaurantes():
    '''Essa função exibe a lista de restaurantes cadastrados.'''
    exibir_subtitulo('Lista de restaurantes\n')
    print(f'{'Nome do restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | {'Status'}')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria_restaurante = restaurante['categoria']
        ativo = 'Ativo' if restaurante['ativo'] else 'Desativado'
        print(f'- {nome_restaurante.ljust(20)} | {categoria_restaurante.ljust(20)} | {ativo}')
    voltar_ao_menu_principal()

def alterando_estado_do_restaurante():
    '''Essa função altera o estado do restaurante.'''
    exibir_subtitulo('Alterar estado do restaurante\n')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja ativar: ')
    restaurante_encontrado = False
    for restaurante in restaurantes:
        if nome_do_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_do_restaurante} foi ativado com sucesso!' if restaurante['ativo'] else f'O restaurante {nome_do_restaurante} foi desativado com sucesso!'
            print(mensagem)
    if not restaurante_encontrado:
        print(f'Restaurante {nome_do_restaurante} não encontrado.')
    voltar_ao_menu_principal()

def escolher_opcoes():
    try:
        opcao_escolhida = int(input('Digite a opção desejada: '))
        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alterando_estado_do_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
            opcao_invalida()

def main():
    os.system('cls')
    exibir_nome_do_programa()
    exibir_menu()
    escolher_opcoes()

if __name__ == '__main__':
    main()



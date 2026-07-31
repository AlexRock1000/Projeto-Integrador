from instituiçao_ensino.cadastro_instituicao import cadastrar_instituicaoEnsino
from instituiçao_ensino.mostrar_instituicao import listar_instituicaoEnsino, mostrar_instituicao_por_codigo

from utils.menu_utils import run_menu_loop


def _cadastrar_curso():
    from instituiçao_ensino.autenticacao import realizar_login_instituicao, cadastrar_curso
    sucesso_login = realizar_login_instituicao()
    if sucesso_login:
        cadastrar_curso(sucesso_login)
    else:
        print("Precisa estar logado para cadastrar um curso!")


def opçoes_menu_instituicao():
    options = [
        ("CADASTRAR NOVA INSTITUIÇÃO DE ENSINO", cadastrar_instituicaoEnsino),
        ("CADASTRAR CURSO", _cadastrar_curso),
    ]

    run_menu_loop(options, title="MENU INSTITUIÇÃO DE ENSINO")
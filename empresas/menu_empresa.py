from empresas.mostrar_empresa import listar_empresas, mostrar_empresa_por_codigo
from empresas.cadastrar_empresa import cadastrar_empresa

from utils.menu_utils import run_menu_loop


def _cadastrar_vaga():
    from empresas.autenticacao import realizar_login_empresa, cadastrar_vaga
    sucesso_login = realizar_login_empresa()
    if sucesso_login:
        cadastrar_vaga(sucesso_login)
    else:
        print("Precisa estar logado para cadastrar uma vaga!")


def opçoes_menu_empresa():
    options = [
        ("CADASTRAR NOVA EMPRESA", cadastrar_empresa),
        ("CADASTRAR UMA VAGA", _cadastrar_vaga),
    ]

    run_menu_loop(options, title="MENU EMPRESA")
from candidato.cadastra_candidato import cadastrar_candidato
from candidato.mostrar_candidato import listar_candidatos, mostrar_candidato_por_codigo

from utils.menu_utils import run_menu_loop


def _entrar_vagas():
    from candidato.autenticacao import realizar_login_candidato
    sucesso_login = realizar_login_candidato()
    if sucesso_login:
        from vagas.menu_vagas_candidato import opçoes_menu_vagas
        opçoes_menu_vagas(sucesso_login)
    else:
        print("Precisa estar logado para se candidatar a uma vaga!")


def _entrar_cursos():
    from candidato.autenticacao import realizar_login_candidato
    sucesso_login = realizar_login_candidato()
    if sucesso_login:
        from cursos.menu_curso_candidato import opçoes_menu_cursos
        opçoes_menu_cursos(sucesso_login)
    else:
        print("Precisa estar logado para acessar os cursos!")


def opçoes_menu_candidato():
    options = [
        ("CADASTRAR NOVO CANDIDATO", cadastrar_candidato),
        ("ÁREA VAGAS", _entrar_vagas),
        ("ÁREA CURSOS", _entrar_cursos),
    ]

    run_menu_loop(options, title="MENU CANDIDATO")

from cursos.cadastrar_cursos import cadastrar_curso
from cursos.mostrar_cursos import listar_cursos

from utils.menu_utils import run_menu_loop


def opçoes_menu_cursos_instituicao(id_instituicao_logada):
    options = [
        ("CADASTRAR UM NOVO CURSO", lambda: cadastrar_curso(id_instituicao_logada)),
        ("MOSTRAR CURSOS CADASTRADOS", lambda: mostrar_cursos_cadastrados()),
    ]

    run_menu_loop(options, title="MENU CURSOS")


def mostrar_cursos_cadastrados():
    cursos = listar_cursos()
    if not cursos:
        print("\nNenhum curso cadastrado.")
        return

    for curso in cursos:
        curso.mostrar()
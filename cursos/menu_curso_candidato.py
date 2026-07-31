from cursos.mostrar_cursos import listar_cursos, mostrar_curso_por_codigo, meus_cursos

from utils.menu_utils import run_menu_loop


def opçoes_menu_cursos(id_candidato_logado):
    options = [
        ("MOSTRAR TODOS CURSOS", lambda: mostrar_cursos()),
        ("PROCURAR CURSO POR CÓDIGO", lambda: mostrar_curso()),
        ("SE CANDIDATAR A UM CURSO", lambda: __inscrever_curso(id_candidato_logado)),
        ("MEUS CURSOS", lambda: meus_cursos(id_candidato_logado)),
    ]

    run_menu_loop(options, title="MENU CURSOS")


def __inscrever_curso(id_candidato_logado):
    from cursos.cadastrar_cursos import inscriçao_curso
    inscriçao_curso(id_candidato_logado)


def mostrar_cursos():
    cursos = listar_cursos()
    if not cursos:
        print("\nNenhum curso cadastrado.")
        return

    for curso in cursos:
        curso.mostrar()


def mostrar_curso():
    try:
        codigo = int(input("Qual o código do curso: "))
        curso = mostrar_curso_por_codigo(codigo)
        if curso:
            curso.mostrar()
        else:
            print("\nCusrso não encontrado.")

    except ValueError:
        print("Erro: Insira um código válido.")
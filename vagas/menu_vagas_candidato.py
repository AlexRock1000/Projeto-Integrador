from vagas.mostrar_vagas import listar_vagas, mostrar_vaga_por_codigo, minhas_vagas

from utils.menu_utils import run_menu_loop


def opçoes_menu_vagas(id_candidato_logado):
    options = [
        ("MOSTRAR TODAS AS VAGAS", lambda: mostrar_vagas()),
        ("PROCURAR VAGA POR CÓDIGO", lambda: mostrar_vaga()),
        ("SE CANDIDATAR A UMA VAGA", lambda: __inscrever_vaga(id_candidato_logado)),
        ("MINHAS VAGAS", lambda: minhas_vagas(id_candidato_logado)),
    ]

    run_menu_loop(options, title="MENU VAGAS")


def __inscrever_vaga(id_candidato_logado):
    from vagas.cadastrar_vagas import inscriçao_vaga
    inscriçao_vaga(id_candidato_logado)


def mostrar_vagas():
    vagas = listar_vagas()
    if not vagas:
        print("\nNenhuma vaga cadastrada.")
        return

    for vaga in vagas:
        vaga.mostrar()


def mostrar_vaga():
    try:
        codigo = int(input("Qual o código da vaga: "))
        vaga = mostrar_vaga_por_codigo(codigo)
        if vaga:
            vaga.mostrar()
        else:
            print("\nVaga não encontrada.")

    except ValueError:
        print("Erro: Insira um código válido.")
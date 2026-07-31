from vagas.cadastrar_vagas import cadastrar_vagas
from vagas.mostrar_vagas import listar_vagas

from utils.menu_utils import run_menu_loop


def opçoes_menu_vagas_empresa(id_empresa_logada):
    options = [
        ("CADASTRAR UMA NOVA VAGA", lambda: cadastrar_vagas(id_empresa_logada)),
        ("MOSTRAR VAGAS CADASTRADAS", lambda: mostrar_vagas_cadastradas()),
    ]

    run_menu_loop(options, title="MENU VAGAS")


def mostrar_vagas_cadastradas():
    vagas = listar_vagas()
    if not vagas:
        print("\nNenhuma vaga cadastrada.")
        return

    for vaga in vagas:
        vaga.mostrar()

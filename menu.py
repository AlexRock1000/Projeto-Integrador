from administrador.menu_administrador import opçoes_menu_administrador
from candidato.menu_candidato import opçoes_menu_candidato
from empresas.menu_empresa import opçoes_menu_empresa
from instituiçao_ensino.menu_instituicao import opçoes_menu_instituicao

from utils.menu_utils import run_menu_loop


def opçoes_menu():
    options = [
        ("ÁREA ADMINISTRADOR", opçoes_menu_administrador),
        ("ÁREA DE CANDIDATO", opçoes_menu_candidato),
        ("ÁREA EMPRESA", opçoes_menu_empresa),
        ("ÁREA INSTITUIÇÃO DE ENSINO", opçoes_menu_instituicao),
    ]

    run_menu_loop(options, title="MENU PRINCIPAL")


if __name__ == "__main__":
    opçoes_menu()
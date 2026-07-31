from administrador.administrador import Administradores
from administrador.cadastro_administrador import cadastrar_administrador
from administrador.mostrar_administrador import listar_administradores, mostrar_administrador_por_codigo
from candidato.mostrar_candidato import listar_candidatos, mostrar_candidato_por_codigo
from empresas.mostrar_empresa import listar_empresas, mostrar_empresa_por_codigo
from instituiçao_ensino.mostrar_instituicao import listar_instituicaoEnsino, mostrar_instituicao_por_codigo

from utils.menu_utils import run_menu_loop


def opçoes_menu_administrador():
    options = [
        ("CADASTRAR NOVO ADMINISTRADOR", cadastrar_administrador),
        ("MOSTRAR ADMINISTRADORES", lambda: mostrar_administradores()),
        ("PROCURAR ADMINISTRADOR POR CÓDIGO", lambda: mostrar_administrador()),
        ("MOSTRAR CANDIDATOS CADASTRADOS", lambda: mostrar_candidatos()),
        ("PROCURAR CANDIDATO POR CÓDIGO", lambda: mostrar_candidato()),
        ("MOSTRAR EMPRESAS", lambda: mostrar_empresas()),
        ("PROCURAR EMPRESA POR CÓDIGO", lambda: mostrar_empresa()),
        ("MOSTRAR INSTITUIÇÕES DE ENSINO", lambda: mostrar_instituicoes()),
        ("PROCURAR INSTITUIÇÃO DE ENSINO POR CÓDIGO", lambda: mostrar_instituicao()),
    ]

    run_menu_loop(options, title="MENU ADMINISTRADOR")

def mostrar_administradores():
    administradores = listar_administradores()
    if not administradores:
        print("Nenhum administrador cadastrado.")
        return

    for administrador in administradores:
        administrador.mostrar()

def mostrar_administrador():
    try:
        codigo = int(input("Qual o código do administrador: "))
        administrador = mostrar_administrador_por_codigo(codigo)
        if administrador:
            administrador.mostrar_por_codigo()
        else:
            print("Administrador não encontrado.")

    except ValueError:
        print("Erro: Insira um código válido.")

def mostrar_candidatos():
    candidatos = listar_candidatos()
    if not candidatos:
        print("\nNenhum candidato cadastrado.")
        return

    for candidato in candidatos:
        candidato.mostrar()

def mostrar_candidato():
    try:
        codigo = int(input("Qual o código do candidato: "))
        candidato = mostrar_candidato_por_codigo(codigo)
        if candidato:
            candidato.mostrar_por_codigo()
        else:
            print("\nCandidato não encontrado.")

    except ValueError:
        print("Erro: Insira um código válido.")

def mostrar_empresas():
    empresas = listar_empresas()
    if not empresas:
        print("Nenhuma empresa cadastrada.")
        return

    for empresa in empresas:
        empresa.mostrar()

def mostrar_empresa():
    try:
        codigo = int(input("Qual o código da empresa: "))
        empresa = mostrar_empresa_por_codigo(codigo)
        if empresa:
            empresa.mostrar_por_codigo()
        else:
            print("Empresa não encontrada.")

    except ValueError:
        print("Erro: Insira um código válido.")

def mostrar_instituicoes():
    instituicoes = listar_instituicaoEnsino()
    if not instituicoes:
        print("Nenhuma instituição de ensino cadastrada.")
        return

    for instituicao in instituicoes:
        instituicao.mostrar()

def mostrar_instituicao():
    try:
        codigo = int(input("Qual o código da instituição de ensino: "))
        instituicao = mostrar_instituicao_por_codigo(codigo)
        if instituicao:
            instituicao.mostrar_por_codigo()
        else:
            print("Instituição de ensino não encontrada.")

    except ValueError:
        print("Erro: Insira um código válido.")
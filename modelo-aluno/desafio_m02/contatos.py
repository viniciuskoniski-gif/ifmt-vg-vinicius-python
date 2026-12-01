"""Funções do gerenciador de contatos (Desafio do Módulo 02)."""
import json
from pathlib import Path

ARQUIVO = Path("contatos.json")


def carregar_contatos():
    if ARQUIVO.exists():
        try:
            return json.loads(ARQUIVO.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print("O arquivo de contatos está inválido. Começando uma lista vazia.")
            return []
    return []


def salvar_contatos(contatos):
    ARQUIVO.write_text(
        json.dumps(contatos, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def organizar(contatos):
    contatos.sort(key=lambda contato: contato["nome"].casefold())


def adicionar_contato(contatos):
    nome = input("Nome: ").strip()
    telefone = input("Telefone: ").strip()

    if not nome or not telefone:
        print("Nome e telefone são obrigatórios.")
        return

    contatos.append({"nome": nome, "telefone": telefone})
    organizar(contatos)
    salvar_contatos(contatos)
    print(f"Contato de {nome} adicionado!")


def listar_contatos(contatos):
    if not contatos:
        print("Sua lista ainda está vazia.")
        return

    organizar(contatos)
    for contato in contatos:
        print(f'{contato["nome"]} — {contato["telefone"]}')


def buscar_contato(contatos):
    busca = input("Digite o nome para buscar: ").strip().casefold()
    encontrados = [
        contato for contato in contatos if busca in contato["nome"].casefold()
    ]

    if encontrados:
        for contato in encontrados:
            print(f'{contato["nome"]} — {contato["telefone"]}')
    else:
        print("Nenhum contato encontrado.")


def main():
    contatos = carregar_contatos()
    organizar(contatos)

    while True:
        print("\n--- Lista de contatos ---")
        print("1. Adicionar contato")
        print("2. Listar contatos")
        print("3. Buscar contato")
        print("4. Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            adicionar_contato(contatos)
        elif opcao == "2":
            listar_contatos(contatos)
        elif opcao == "3":
            buscar_contato(contatos)
        elif opcao == "4":
            print("Até mais!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()

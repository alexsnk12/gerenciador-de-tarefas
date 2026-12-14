import json
import os

ARQUIVO = "tarefas.json"


def carregar():
    if os.path.exists(ARQUIVO):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as f:
                dados = json.load(f)
            if isinstance(dados, list):
                return dados
        except (json.JSONDecodeError, OSError):
            print("Arquivo de tarefas ilegível; começando com lista vazia.")
    return []


def salvar(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, ensure_ascii=False, indent=2)


def listar(tarefas):
    if not tarefas:
        print("Nenhuma tarefa ainda.")
    for i, t in enumerate(tarefas, 1):
        marca = "✔" if t["feita"] else " "
        print(f"{i}. [{marca}] {t['titulo']}")


def escolher_tarefa(tarefas):
    listar(tarefas)
    if not tarefas:
        return None
    try:
        n = int(input("Número da tarefa: "))
    except ValueError:
        print("Digite um número válido.")
        return None
    if not 1 <= n <= len(tarefas):
        print("Número fora da lista.")
        return None
    return n - 1


def main():
    tarefas = carregar()
    while True:
        print("\n1-Listar 2-Adicionar 3-Concluir 4-Remover 0-Sair")
        op = input("Escolha: ").strip()
        if op == "1":
            listar(tarefas)
        elif op == "2":
            titulo = input("Nova tarefa: ").strip()
            if not titulo:
                print("A tarefa não pode ficar vazia.")
                continue
            tarefas.append({"titulo": titulo, "feita": False})
            salvar(tarefas)
        elif op == "3":
            indice = escolher_tarefa(tarefas)
            if indice is not None:
                tarefas[indice]["feita"] = True
                salvar(tarefas)
        elif op == "4":
            indice = escolher_tarefa(tarefas)
            if indice is not None:
                tarefas.pop(indice)
                salvar(tarefas)
        elif op == "0":
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()

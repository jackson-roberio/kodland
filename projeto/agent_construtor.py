"""
Projeto 1: Simulador de Construção do Agent (Estilo Minecraft)
Autor: Jackson Roberio
Conceitos aplicados: variáveis, listas, condicionais (if/else), laços de repetição (for e while) e funções.
"""

import time


def desenhar_grade(grade):
    """Exibe o mapa 2D no terminal usando símbolos visuais. Finaliza com uma linha divisória (-)."""
    print("\n--- CENÁRIO (X = horizontal, Y = altura) ---")
    for linha in grade:
        print(" ".join(linha))
    print("-" * 50)


def construir_parede(largura, altura, bloco):
    """Usa loops aninhados para preencher a estrutura bloco por bloco."""
    # Cria uma matriz vazia representando o céu ('.')
    mundo = [["." for _ in range(largura)] for _ in range(altura)]

    print(f"\n[Agent] Iniciando construção: {largura}x{altura} com bloco '{bloco}'...")

    # Loop externo percorre a altura (de baixo para cima)
    for y in range(altura - 1, -1, -1):
        # Loop interno percorre a largura (esquerda para direita)
        for x in range(largura):
            mundo[y][x] = bloco
            desenhar_grade(mundo)
            time.sleep(0.15)  # Pausa curta para visualizar o passo a passo

    print("[Agent] Construção concluída com sucesso!")


def menu():
    """Exibe o menu interativo e valida as entradas do usuário."""
    blocos_disponiveis = {
        "1": ("#", "Tijolo de Pedra"),
        "2": ("=", "Madeira de Carvalho"),
        "3": ("*", "Bloco de Diamante"),
    }

    while True:
        print("\n=== SIMULADOR DE AUTOMAÇÃO DO AGENT ===")
        print("Escolha o material do bloco:")
        for chave, (simbolo, nome) in blocos_disponiveis.items():
            print(f"  {chave} - {nome} ({simbolo})")
        print("  0 - Sair")

        opcao = input("Opção: ").strip()
        if opcao == "0":
            print("Encerrando simulador. Até a próxima aula!")
            break

        if opcao not in blocos_disponiveis:
            print("Opção inválida! Tente novamente.")
            continue

        try:
            largura = int(input("Largura da parede (2 a 12): "))
            altura = int(input("Altura da parede (2 a 8): "))

            if not (2 <= largura <= 12 and 2 <= altura <= 8):
                print("Use valores dentro do intervalo permitido.")
                continue

            simbolo, _ = blocos_disponiveis[opcao]
            construir_parede(largura, altura, simbolo)

        except ValueError:
            print("Por favor, digite apenas números inteiros.")


if __name__ == "__main__":
    menu()

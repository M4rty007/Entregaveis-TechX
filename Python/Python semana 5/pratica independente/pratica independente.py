import re


class NotaInvalidaError(Exception):
    """Exceção para registros de notas inválidos."""
    pass


def processar_notas():
    """Lê as notas, calcula a média e gera um relatório."""

    notas = []

    # Padrão: nome do aluno;nota
    padrao = r"^[A-Za-zÀ-ÿ ]+;\d{1,2}(?:[.,]\d{1,2})?$"

    try:
        # Leitura do arquivo
        with open("notas.txt", "r", encoding="utf-8") as arquivo:
            for numero_linha, linha in enumerate(arquivo, start=1):
                linha = linha.strip()

                try:
                    if not re.fullmatch(padrao, linha):
                        raise NotaInvalidaError(
                            f"Formato inválido na linha {numero_linha}."
                        )

                    nome, nota_texto = linha.split(";")
                    nota = float(nota_texto.replace(",", "."))

                    if not 0 <= nota <= 10:
                        raise NotaInvalidaError(
                            f"Nota inválida para {nome}: {nota}."
                        )

                    notas.append((nome, nota))

                except NotaInvalidaError as erro:
                    print(f"Erro: {erro}")

        if not notas:
            raise ValueError("Nenhuma nota válida foi encontrada.")

        # Cálculo da média
        media = sum(nota for _, nota in notas) / len(notas)

        # Geração do relatório
        with open("relatorio.txt", "w", encoding="utf-8") as arquivo:
            arquivo.write("===== RELATÓRIO DE NOTAS =====\n\n")

            for nome, nota in notas:
                situacao = "Aprovado" if nota >= 7 else "Reprovado"

                arquivo.write(
                    f"Aluno: {nome} | Nota: {nota:.2f} | "
                    f"Situação: {situacao}\n"
                )

            arquivo.write(f"\nMédia da turma: {media:.2f}\n")

    except FileNotFoundError:
        print("Erro: arquivo notas.txt não encontrado.")

    except ValueError as erro:
        print(f"Erro: {erro}")

    else:
        print("Processamento concluído com sucesso!")
        print(f"Média da turma: {media:.2f}")
        print("Relatório salvo em relatorio.txt.")

    finally:
        print("Finalizando processamento...")


# Execução do programa
processar_notas()
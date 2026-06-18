
nomes = []
medias = []

while True:
    print("\n SISTEMA DE NOTAS DA TURMA ")
    print("1 - Cadastrar aluno")
    print("2 - Mostrar alunos")
    print("3 - Remover aluno")
    print("4 - Relatório final")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome do aluno: ")

        if nome in nomes:
            print("Esse aluno já está cadastrado!")
        else:
            soma = 0

            for i in range(1, 4):
                while True:
                    nota = float(input(f"Digite a {i}ª nota: "))

                    if 0 <= nota <= 10:
                        soma += nota
                        break
                    else:
                        print("Nota inválida! Digite uma nota entre 0 e 10.")

            media = soma / 3

            nomes.append(nome)
            medias.append(media)

            print("Aluno cadastrado com sucesso!")

    elif opcao == "2":
        if len(nomes) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            print("\n LISTA DE ALUNOS")

            for i in range(len(nomes)):
                if medias[i] >= 6:
                    situacao = "Aprovado"
                else:
                    situacao = "Reprovado"

                print(f"Aluno: {nomes[i]}")
                print(f"Média: {medias[i]:.2f}")
                print(f"Situação: {situacao}")
                print("-" * 30)

    elif opcao == "3":
        nome_remover = input("Digite o nome do aluno que deseja remover: ")

        if nome_remover in nomes:
            indice = nomes.index(nome_remover)

            nomes.pop(indice)
            medias.pop(indice)

            print("Aluno removido com sucesso!")
        else:
            print("Aluno não encontrado.")

    elif opcao == "4":
        if len(nomes) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            total_alunos = len(nomes)

            aprovados = 0
            reprovados = 0
            soma_medias = 0

            for media in medias:
                soma_medias += media

                if media >= 6:
                    aprovados += 1
                else:
                    reprovados += 1

            media_geral = soma_medias / total_alunos

            maior_media = max(medias)
            menor_media = min(medias)

            indice_maior = medias.index(maior_media)
            indice_menor = medias.index(menor_media)

            print("\n RELATÓRIO FINAL")
            print(f"Total de alunos: {total_alunos}")
            print(f"Aprovados: {aprovados}")
            print(f"Reprovados: {reprovados}")
            print(f"Média geral da turma: {media_geral:.2f}")
            print(f"Maior média: {nomes[indice_maior]} ({maior_media:.2f})")
            print(f"Menor média: {nomes[indice_menor]} ({menor_media:.2f})")

    elif opcao == "5":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida! Tente novamente.")
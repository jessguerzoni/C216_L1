alunos = []
sequenciais = {}  # controla o número sequencial de cada curso


def gerar_matricula(curso):
    curso = curso.upper()
    if curso not in sequenciais:
        sequenciais[curso] = 1
    else:
        sequenciais[curso] += 1
    return f"{curso}{sequenciais[curso]}"


def cadastrar_aluno():
    nome = input("Digite o nome do aluno: ")
    email = input("Digite o e-mail do aluno: ")
    curso = input("Digite o curso do aluno (ex: GES, GEC, GEA...): ").upper()

    matricula = gerar_matricula(curso)

    alunos.append({
        "nome": nome,
        "email": email,
        "curso": curso,
        "matricula": matricula
    })

    print(f"Aluno {nome} cadastrado com sucesso! Matrícula: {matricula}")


def listar_alunos():
    if not alunos:
        print("Nenhum aluno cadastrado.")
    else:
        for aluno in alunos:
            print(f"Matrícula: {aluno['matricula']}, Nome: {aluno['nome']}, "
                  f"E-mail: {aluno['email']}, Curso: {aluno['curso']}")


def atualizar_aluno():
    matricula = input("Digite a matrícula do aluno a ser atualizado: ").upper()
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            aluno["email"] = input("Digite o novo e-mail: ") or aluno["email"]
            aluno["curso"] = input("Digite o novo curso: ") or aluno["curso"]
            print("Aluno atualizado com sucesso!")
            return
    print("Aluno não encontrado.")


def remover_aluno():
    matricula = input("Digite a matrícula do aluno a ser removido: ").upper()
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            alunos.remove(aluno)
            print("Aluno removido com sucesso!")
            return
    print("Aluno não encontrado.")


def main():
    while True:
        print("\nMenu de Opções:")
        print("1. Cadastrar aluno")
        print("2. Listar alunos")
        print("3. Atualizar aluno")
        print("4. Remover aluno")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            cadastrar_aluno()
        elif opcao == '2':
            listar_alunos()
        elif opcao == '3':
            atualizar_aluno()
        elif opcao == '4':
            remover_aluno()
        elif opcao == '5':
            print("Saindo...")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()

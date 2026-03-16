from dados import funcionarios_saude

continuar = "s"

while continuar =="s":

    print("=== Sistema de análise de funcionários ===")

    print("1- Total de funcionários")
    print("2- Média salarial")
    print("3- Maior remuneração")
    print("4- Funcionários mais experientes")
    print("5- Funcionários por departamento")

    opcao = input("Digite uma opção (1 a 5): ")

    if opcao == "1":

        total_funcionarios = len(funcionarios_saude)
        print("Total de funcionários: ", total_funcionarios)

    elif opcao == "2":

        soma_salarios = 0

        for f in funcionarios_saude:
            soma_salarios = soma_salarios + f["salario"]

        media = soma_salarios / len(funcionarios_saude)

        print("Média salarial: R$ ", int(media))

    elif opcao == "3":

        maior_salario = funcionarios_saude[0]["salario"]
        departamento_maior = funcionarios_saude[0]["departamento"]

        for f in funcionarios_saude:

            if f["salario"] > maior_salario:
                maior_salario = f["salario"]
                departamento_maior = f["departamento"]

        print("A maior remuneração é: R$ ", int(maior_salario))
        print("Departamento: ", departamento_maior)

    elif opcao == "4":

        print("Funcionário com mais de 5 anos de experiência: ")

        for f in funcionarios_saude:

            if f["anos_experiencia"] > 5:
                print(f["nome"], "-", f["anos_experiencia"], "-", "anos.")

    elif opcao == "5":

        print("Funcionários por departamento: ")
        departamentos = {}

        for f in funcionarios_saude:

            depto = f["departamento"]

            if depto in departamentos:
                departamentos[depto] = departamentos[depto] + 1

            else:
                departamentos[depto] = 1

        for depto in departamentos:

            print(depto, ":", departamentos[depto])

    continuar = input("Quer fazer outra análise? (s/n): ")

print("Programa encerrado.")
    
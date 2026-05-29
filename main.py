def calcular_imc(peso, altura_cm):
    altura_m = altura_cm / 100
    return peso / (altura_m * altura_m)


def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Excesso de peso"
    else:
        return "Obesidade"


def obter_dados():
    while True:
        try:
            peso = float(input("Introduza o peso (kg): "))
            altura = float(input("Introduza a altura (cm): "))

            if peso <= 0:
                raise ValueError("O peso deve ser positivo.")

            if altura <= 0:
                raise ValueError("A altura deve ser superior a zero.")

            return peso, altura

        except ValueError as erro:
            print(f"\nErro: {erro}")
            print("Tente novamente.\n")


def main():
    total_consultas = 0
    soma_imcs = 0
    classificacoes = {}

    while True:

        peso, altura = obter_dados()

        imc = calcular_imc(peso, altura)
        classificacao = classificar_imc(imc)

        total_consultas += 1
        soma_imcs += imc

        if classificacao in classificacoes:
            classificacoes[classificacao] += 1
        else:
            classificacoes[classificacao] = 1

        print(f"\nIMC: {imc:.2f}")
        print(f"Classificação: {classificacao}")

        continuar = input(
            "\nDeseja efetuar outra consulta? (s/n): "
        ).lower()

        if continuar != "s":
            break

    print("\n===== RESUMO =====")

    print(f"Total de consultas: {total_consultas}")

    media_imc = soma_imcs / total_consultas
    print(f"Média dos IMC: {media_imc:.2f}")

    classificacao_mais_frequente = max(
        classificacoes,
        key=classificacoes.get
    )

    print(
        f"Classificação mais frequente: "
        f"{classificacao_mais_frequente}"
    )


if __name__ == "__main__":
    main()
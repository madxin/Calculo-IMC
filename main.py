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


def main():
    peso = float(input("Introduza o peso (kg): "))
    altura_cm = float(input("Introduza a altura (cm): "))

    imc = calcular_imc(peso, altura_cm)
    classificacao = classificar_imc(imc)

    print(f"\nIMC: {imc:.2f}")
    print(f"Classificação: {classificacao}")


if __name__ == "__main__":
    main()
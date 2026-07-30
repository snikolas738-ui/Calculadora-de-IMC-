"""
Calculadora de IMC (Índice de Massa Corporal)
Autor: Nikolas Pereira Santos

Pede o peso (kg) e a altura (m) do usuário, calcula o IMC
e classifica o resultado de acordo com a tabela da OMS.
"""


def calcular_imc(peso: float, altura: float) -> float:
    """Calcula o IMC a partir do peso (kg) e altura (m)."""
    return peso / (altura ** 2)


def classificar_imc(imc: float) -> str:
    """Retorna a classificação do IMC segundo a tabela da OMS."""
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    elif imc < 35:
        return "Obesidade grau I"
    elif imc < 40:
        return "Obesidade grau II"
    else:
        return "Obesidade grau III"


def ler_float(mensagem: str) -> float:
    """Lê um número do usuário, repetindo até que seja válido."""
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(entrada)
            if valor <= 0:
                print("Por favor, digite um valor maior que zero.")
                continue
            return valor
        except ValueError:
            print("Valor inválido. Digite apenas números (ex: 70.5).")


def main():
    print("=" * 40)
    print("       CALCULADORA DE IMC")
    print("=" * 40)

    peso = ler_float("Digite seu peso em kg (ex: 70.5): ")
    altura = ler_float("Digite sua altura em metros (ex: 1.75): ")

    imc = calcular_imc(peso, altura)
    classificacao = classificar_imc(imc)

    print("-" * 40)
    print(f"Seu IMC é: {imc:.2f}")
    print(f"Classificação: {classificacao}")
    print("-" * 40)


if __name__ == "__main__":
    main()

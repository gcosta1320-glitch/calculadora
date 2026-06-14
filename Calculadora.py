

def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return "Erro: Divisão por zero não é permitida!"
    return a / b

def exibir_menu():
    print("\n" + "="*30)
    print("      CALCULADORA SIMPLES")
    print("="*30)
    print("1. Somar (+)")
    print("2. Subtrair (-)")
    print("3. Multiplicar (*)")
    print("4. Dividir (/)")
    print("5. Sair")
    print("="*30)

def obter_numero(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Entrada inválida! Por favor, digite um número válido.")

def executar_calculadora():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1-5): ").strip()

        if opcao == '5':
            print("\nObrigado por usar a calculadora! Até logo.")
            break

        if opcao in ['1', '2', '3', '4']:
            print("\n--- Entrada de Dados ---")
            num1 = obter_numero("Digite o primeiro número: ")
            num2 = obter_numero("Digite o segundo número: ")

            print("\n--- Resultado ---")
            if opcao == '1':
                resultado = soma(num1, num2)
                print(f"Resultado: {num1} + {num2} = {resultado}")
            elif opcao == '2':
                resultado = subtracao(num1, num2)
                print(f"Resultado: {num1} - {num2} = {resultado}")
            elif opcao == '3':
                resultado = multiplicacao(num1, num2)
                print(f"Resultado: {num1} * {num2} = {resultado}")
            elif opcao == '4':
                resultado = divisao(num1, num2)
                if isinstance(resultado, str):
                    print(resultado)
                else:
                    print(f"Resultado: {num1} / {num2} = {resultado}")
            
            input("\nPressione Enter para continuar...")
        else:
            print("\nOpção inválida! Selecione um número de 1 a 5.")

if __name__ == "__main__":
    executar_calculadora()
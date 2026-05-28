from filter import validacao

def entrada():
    while True:
        cpf = input("Informe seu CPF: ")
        if not cpf:
            print("Por gentileza, informe os 11 caracteres do CPF\n")
            continue

        validado = validacao(cpf)
        
        if validado == 1:
            print("CPF inválido: o CPF deve conter apenas números")
            continue
        elif validado == 2:
            print("CPF inválido: devem ser exatamente 11 caracteres")
            continue

        print(f"CPF válido")
        break

if __name__ == "__main__":
    entrada()
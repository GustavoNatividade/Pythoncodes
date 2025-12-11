

n1 = float(input("digite seu primeiro numero: "))

n2 = float(input("digite o seu segundo numero: "))
                
op = input("escolha a operacao (+ - / *): ")

if op == "+":
    print("resultado: ", n1 + n2)

elif op == "-":
    print("resultado: ", n1 - n2)

elif op == "/":
    if n2 == 0:
        print("erro: divisao por zero nao e permitida") 
    else: print("resultado: ", n1 / n2)

elif op == "*":
    print("resultado: ", n1 * n2)
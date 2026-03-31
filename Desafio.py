constante_bonus = 1000

#1 O programa deve começar solicitando ao usuário que insira seu nome.
nome_usurario = input("Digite o seu nome: ")
#2 Em seguida, o programa deve pedir ao usuário para inserir o valor do seu salário. Considere que este valor pode ser um número decimal.
salario_usuario = float(input("Digite o seu salario: "))
#3 Depois, o programa deve solicitar a porcentagem do bônus recebido pelo usuário, que também pode ser um número decimal.
bonus_usuario = float(input("Digite o seu bonus: "))
#4 O cálculo do KPI do bônus de 2024 é de 1000 + salario * bônus
valor_do_bonus = constante_bonus + salario_usuario * bonus_usuario
#5 Finalmente, o programa deve imprimir uma mensagem no seguinte formato: "Olá [nome], o seu valor bônus foi de 5000".
print(f"O usuario `{nome_usurario} possui o bonus de {valor_do_bonus}")
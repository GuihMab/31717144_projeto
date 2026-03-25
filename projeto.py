import os
os.system('cls')
from datetime import datetime, timedelta

def calculo_montante(capital, taxa_juros, meses):
    return capital * (1 + taxa_juros / 100) ** meses

try:
    tipo = input('Informe o tipo de investimento (CDB ou LCI): ')
    capital = float(input("Digite o valor do capital: "))
    juros = float(input("Digite a taxa de juros mensal (em %): "))
    meses = int(input("Digite o número de meses: "))

    
    if capital <= 0 or juros < 0 or meses <= 0:
        raise ValueError
    
    if tipo not in ['CDB', 'LCI']:
        raise ValueError
    
    montante = calculo_montante(capital, juros, meses)

    
    data_inicio = datetime.today()
    data_vencimento = data_inicio + timedelta(meses*30)

    
    print("\nResumo do investimento:")
    print(f"Tipo de investimento: {tipo}")
    print(f"Capital inicial: R$ {capital:.2f}")
    print(f"Taxa de juros: {juros:.2f}%")
    print(f"Prazo: {meses} meses")
    print(f"Valor corrigido no final do período: R$ {montante:.2f}")


    print("\nDatas:")
    print(f"Aplicação: {data_inicio.strftime('%d/%m/%Y')}")
    print(f"Vencimento: {data_vencimento.strftime('%d/%m/%Y')}")
    print(f'Pressione enter para sair...')

except ValueError:
    print("\nInformação inválida!")
    print("Insira informações invalidas")

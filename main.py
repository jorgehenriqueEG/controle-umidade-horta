plantas = {
    'Alface': [35, 42, 38],
    'Tomate': [55, 60, 58],
    'Manjericão': [28, 30, 32],
    'Pepino': [45, 48, 47]
}

umidade_limite = 40
plantas_para_regar = []

for nome, leituras in plantas.items():
    soma = 0
    for valor in leituras:
        soma += valor
    media = soma / len(leituras)
    
    if media < umidade_limite:
        plantas_para_regar.append(nome)

print('Plantas que precisam de rega:')
for planta in plantas_para_regar:
    print(f'- {planta}')

if not plantas_para_regar:
    print('Todas as plantas estão com umidade adequada.')
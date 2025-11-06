# Leia idades de várias pessoas até que o usuário digite -1.
# Calcule a média das idades somente dos maiores de 18 anos.
# Se não houver maiores de idade, exiba mensagem apropriada.
idades = []
while True:
    idade = float(input("Digite sua idade ou -1 para encerrar:  "))
    if idade == -1:
        break
    if idade >= 18:
        idades.append(idade)
if idades:        
    print(f"As idades informadas foram: {idades} e a média delas foi: {sum(idades)/len(idades):.2f}")          
else:
    print("Não hà maiores de idade!")        
#contadores
excelente = 0
bom = 0
ruim = 0

# intervalo do total de entrevistados (50)
for i in range(50):
    print("PESQUISA DE SATISFAÇÃO") 

    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))

    print("Atribua uma nota")
    print("1 - EXCELENTE")
    print("2 - BOM")
    print("3 - RUIM")

    opiniao = int(input("Nota: "))

    #resultado da avaliação
    if opiniao == 1:
        excelente += 1
    elif opiniao == 2:
        bom += 1
    elif opiniao == 3:
        ruim += 1

#Mensagem final
print("RESULTADO FINAL")
print("Total de avaliações EXCELENTE:", excelente)
print("Total de avaliações BOM", bom)
print("Total de avaliações RUIM", ruim)




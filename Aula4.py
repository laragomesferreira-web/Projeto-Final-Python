numeroAlunos = 20
numeroMonitores = 10
numeroConvidados = 40
estaAcomodado = "sim, esta acomodado no dentro dos 100 ingressos disponiveis"
naoEstaAcomodado = "nao, nao esta acomodado no dentro dos 100 ingressos disponiveis"

if numeroAlunos + numeroMonitores + numeroConvidados < 100:
    print(estaAcomodado)
else:
    print(naoEstaAcomodado)
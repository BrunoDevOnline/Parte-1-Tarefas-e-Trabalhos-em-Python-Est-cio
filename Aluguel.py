from conda.instructions import PRINT

Dias = float(input('Por Quantos Dias Você Alugol?'))
kilo = float(input('Por quantos Kms você rodou com ele?'))
Cont1 = Dias * 60
Cont2 =  kilo * 0.15
Tot = Cont1 + Cont2
print('Você Precisara Pagar pelo aluguel, nesses {} dias, e por esses {}, um total de R${}'.format(Dias, kilo, Tot))
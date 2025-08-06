preço = int(input('Qual o preço daquilo que vc comprou? R$'))
desc = preço*5/100
total = preço - desc
print ('pois hj estamos em uma promoção, o seu valor pago R${} sera com o desconto de 5% de R${}. '.format(preço, desc))
print('Total de:', total)
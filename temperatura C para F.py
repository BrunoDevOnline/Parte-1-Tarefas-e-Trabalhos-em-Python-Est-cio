temp = float(input('Quanto será a inversão de Celsius para Fahrenheit??'))
Fah = temp * 9 / 5 + 32
print('A temperatura de {}°C para Fahrenheit é de {}'.format(temp, Fah))
temp2 = float(input('Qual valor de Fahrenheit deseja converter para Celsius?'))
Cel = (temp2 - 32) * 5 / 9
print('Quantidade de {}° Fahrenheit para celsius será de: {}°C'.format(temp2, Cel))
n1 = int(input("Digite um numero ?"))
a1 = n1**(1/2)
a2 = n1**(1/3)
d = n1 * 2
t = n1 * 3
print('a Raiz quadrada de', n1, 'é', a1, 'e a cubica', a2, end=" ")
print("dobro", d, "Triplo", t)

print ('O dobro de {} é {} \nA Tripla {} \na Raiz {}'.format(n1, d, t, a1) )


numeroSecreto = 6

print("Introduce el número secreto")
caracterIntroducido = input()
numeroIntroducido = int (caracterIntroducido)

if (numeroIntroducido == numeroSecreto) :
	print("Has acertado el número secreto, puedes seguir")
else:
	print("No has acertado, inténtalo otra vez")


while numeroSecreto != numeroIntroducido :

	print("Introduce el número secreto")
	caracterIntroducido = input()
	numeroIntroducido = int (caracterIntroducido)

	if (numeroIntroducido == numeroSecreto) :
		print("Has acertado el número secreto, puedes seguir")
	else:
		print("No has acertado, inténtalo otra vez")


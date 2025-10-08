 
ano_actual = 2025;

print( " Dame tu año de nacimiento " );

ano_nacimiento = input();
ano_nacimiento = int(ano_nacimiento);

print( " Has dicho que has nacido en el año " , ano_nacimiento );

edad = ano_actual - ano_nacimiento

if edad > 65 :
	print ( " No pagas ná por ser de la tercera edad " );
elif edad > 18:
	print ( " Te toca pagar 25 leuros " );
else : 
	print ( " Tienes Permiso ? " );
	permiso = input();
	if ( permiso == "si" ):
		print ( " No pagas ná por ser menor " );
	else:
		print ( " No puedes comprar el tiket " );


	

	
		 

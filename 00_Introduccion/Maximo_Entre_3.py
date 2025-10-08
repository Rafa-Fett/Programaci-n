


print ( " Dime el primer número " );
numero1 = input();
numero1_int = int(numero1);

print ( " Dime el segundo número " );
numero2 = input();
numero2_int = int(numero2);

print ( " Dime el tercer número " );
numero3 = input();
numero3_int = int(numero3);

if ( numero1_int > numero2_int ) :
	if ( numero1_int > numero3_int ) :
		print ( " El número mayor es " , numero1_int );


if ( numero2_int > numero1_int ) :
	if ( numero2_int > numero3_int ):	
		print ( " El número mayor es " , numero2_int );

	
if ( numero3_int > numero1_int ) :
	if ( numero3_int > numero2_int ):	
		print ( " El número mayor es " , numero3_int );

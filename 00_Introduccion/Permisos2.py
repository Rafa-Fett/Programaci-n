 
ano_actual = 2025;

print( " Dame tu año de nacimiento " );

ano_nacimiento = input();
ano_nacimiento = int(ano_nacimiento);

print( " Has dicho que has nacido en el año " , ano_nacimiento );

edad = ano_actual - ano_nacimiento

if edad > 65	:
	print ( " No pagas ná por ser de la tercera edad " );

if edad > 18  :
	if edad <65 :	
		print ( " Te tocara pagar 25 leuro " );

if edad < 18 :
	print ("Tienes permiso?") ;
	permiso = input();

if permiso == ( "si" ) :
	print ( " No pagas nada tienes permiso,eres menor de 18 " );
if permiso == ( "no" ) :
	print ( " No puedes comprar el tiket " );		 

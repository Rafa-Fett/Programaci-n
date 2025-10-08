print ( " Dime tu departamento " );

departamento = input();

print ( " Deme tu antiguedad " );
antiguedad = input()

anos_antiguedad = int(antiguedad);

print ( " tienes permiso B2 ? " );
permiso = input();

if permiso == ("si") or permiso ("si") and departamento == ("ADM") and anos_antiguedad > 5 :
	print ( " Tienes plaza parking " );


if permiso == ("no") or permiso == ("no") and departamento == ("") and anos_antiguedad < 5 :
	print ( " No tienes plaza de parking " );

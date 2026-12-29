Python 3.15.0 (tags/v3.15.0:d220409, Oct  9 2026, 11:55:56) [MSC v.1951 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> print("===LA MANCHA DE METROPOLIS===")
... 
... vida = 100
... objetivo = "Proteger Metropolis desde las sombras"
... crush = "La_cajera_de_Sigo_Lois_Lane"
... ex = "hadassa_Lana_Lang"
... 
... misiones = {
...     "1": "Proteger a Metropolis desde las sombras siendo el mejor, la Mancha",
...     "2": "Buscar a la cajera de Sigo_Lois_Lane",
...     "3": "Derrotar a Zod y a los Kandorianos, que quiere apoderarse del mundo",
...     "4": "La mision mas importante de todas, bueno, es un dilema, pero tampoco es tanto dilema, solo que es complicado, pero solo hay que dejarla ir y el pasado tambien, y enfocarme en mi"
... }
... 
... while True:
...     elecciones = input("\nElige una mision(1-4):")
...     
...     if elecciones == "1":
...         print("Tu mision es proteger a Metropolis siendo la Mancha de Metropolis, siendo algo mas para la ciudad, lo que la ciudad necesita que seas")
...     
...     elif elecciones == "2":
...         print("Tu segunda mision sera ahora buscar a la cajera_de_Sigo, la indicada, tu amor verdadero, la indicada, se que suena descabellado, pero ella es tambien especial, si, es bonita, ella es la indicada")
...     
...     elif elecciones == "3":
...         print("Tu tercera mision es derrotar a zod que quiere apoderarse del mundo con los Kandorianos, debes proteger a Metropolis y al mundo de Zod y los Kandorianos como La Mancha")
...     
...     elif elecciones == "4":
...         print("Tu ultima mision, la mas decisiva de todas, y tiene que ser, aunque sea nostalgico, porque tu sabes quien eres, y vas a luchar hasta el final, por tu destino es grande, tienes que dejar ir el pasado, y el fantasma de hadassa, para siempre, ya ella cumplio su funcion, a veces vienen pensamientos intrusivos, pero pelearas contra esos pensamientos intrusivos hasta el final, y esos impulsos hasta el final, porque tu voluntad es mas grande que todo, tu destino es tan grande que ni estan epico, solo debes confiar en ti mismo, porque sabes quien eres, no pensamientos raros ni nada, tu eres tu, hasta el final")
...         break
...     
...     else:
...         print("Esperate, tienes que elegir una mision del juego para jugar,bro")
...         
SyntaxError: multiple statements found while compiling a single statement

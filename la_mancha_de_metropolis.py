print("===LA MANCHA DE METROPOLIS===")

vida = 100
objetivo = "Proteger_Metropolis"
crush = "Emily_Lois_Lane"
ex = "fantasma_del_pasado_Lana_Lang"

while True:
    misiones = input("\n1.Proteger Metropolis desde las sombras,2.Buscar a Emily_Lois_Lane antes de que te olvide,3.Derrotar a Zod,  que quiere apoderarse del mundo con los kandorianos,4.Dejar el pasado atras y el fantasma de ella:")
    if misiones == "1":
        print("Tu primera mision es proteger Metropolis desde las sombras,siendo la Mancha,el vigilante nocturno de Metropolis,desde las sombras,siendo mejor")
    elif misiones == "2":
        print("Tu segunda mision sera buscar a Emily_Lois_Lane,tu verdadero amor finalmente,ella es la indicada")
    elif misiones == "3":
        print("Tu tercera mision Mancha,va ser derrotar al General Zod y a sus Kandorianos que se quieren apoderar de todo el mundo, tu mision es proteger a Metropolis")
        
    elif misiones == "4":
        print("Tu ultima y cuarta mision,la mas importante de todas,soltar el pasado,no dejar que el fantasma de ella te persiga nunca mas,ella ya es otra persona")
        break
    else:
       print("Elige una de las misiones del juego LA MANCHA DE METROPOLIS,aunque es recomendable empezar desde el principio")

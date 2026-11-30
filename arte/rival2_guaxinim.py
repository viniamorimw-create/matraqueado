from rival_folha import gera
# bustos: neutro, piscando, confiante, nervoso, chamuscado, vitória -> 0 normal,1 piscada,2 bravo(nervoso),3 calmo(confiante),4 tenso(nervoso),5 chamuscado,6 vitória
gera('in/rival2_guaxinim.png',look=2,linha_passante=None,
     bustos=[(8,264),(264,514),(514,764),(764,1013),(1013,1262),(1262,1528)],by=(8,298),ordem=[0,1,3,2,3,4,5],
     anda=[(47,206),(284,471),(528,719),(784,963),(1033,1217),(1298,1473)],ar=(305,617),
     senta=[(325,537),(630,854),(939,1193)],sr=(617,1007),topo_senta=721,razao=160/110,
     saida='rival2/v_todos.png',nome='Rival 2 (guaxinim)')

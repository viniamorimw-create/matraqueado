from rival_folha import gera
# folha corrigida (boné sempre de lado, piscada, sem banquinho)
gera('in/rival1_cao2.png',look=0,linha_passante=None,
     bustos=[(54,334),(334,603),(603,866),(866,1094),(1094,1305),(1305,1536)],by=(15,307),ordem=[0,1,3,2,3,4,5],
     anda=[(114,254),(360,518),(602,765),(836,989),(1048,1220),(1310,1456)],ar=(318,654),
     senta=[(383,537),(680,838),(948,1163)],sr=(652,997),topo_senta=713,razao=125/80,
     saida='rival1/v_todos2.png',nome='Rival 1 (vira-lata)')

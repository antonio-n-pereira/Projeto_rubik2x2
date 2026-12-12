from cor import *
from cubo import *
from movimento import *

MOVIMENTOS = ('U', 'L', 'F', 'R', 'B', 'D', "U'", "L'", "F'", "R'", "B'", "D'") 


def est_vizinhos(cubo):
   for mov in MOVIMENTOS:
        roda_cubo(cria_copia_cubo(cubo),str_para_movimento(mov))
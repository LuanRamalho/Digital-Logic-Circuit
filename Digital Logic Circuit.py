import schemdraw
import schemdraw.logic as logic

# Criação do desenho de portas lógicas
with schemdraw.Drawing() as d:
    d += logic.And(inputs=2).color('blue')
    d += logic.Or().right().color('green')
    d += logic.Not().right().color('red')
    d.draw()
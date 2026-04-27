# Ay02 pauta

> **Archivo:** `Ay02_pauta.pdf`  
> **Carpeta:** `Ay2`

---

<!-- Página 1 -->
Pontificia Universidad Cato´lica de Chile, 2026-1
Profesor: V. Verdugo
Ayudantes: J. Cabello & I. Vergara
AYUDANT´IA 2 – SOLUCIONES
IMT2260 TEOR´IA DE APRENDIZAJE AUTOMA´TICO
Pregunta 1. En R2, compare las siguientes dos clases de hipo´tesis:
• H : clasificadores lineales, donde la regi´on positiva es un semiplano.
1
• H : clasificadores cuya regi´on positiva es un pol´ıgono convexo.
2
Suponga que ambas clases se usan con ERM.
Responda:
(1) ¿Cua´l clase tiene mayor poder de representaci´on?
(2) ¿Cua´l puede adaptarse mejor a formas geom´etricas complejas?
(3) ¿Cua´l esperar´ıa que necesite ma´s muestras para generalizar bien?
(4) Explique por qu´e “ser m´as expresiva” no siempre significa “ser mejor para aprender”.
(5) ¿Qu´e relaci´on tiene esto con la idea de PAC learnable?
Solucio´n.
(1) Mayor poder de representacio´n.
La clase H tiene mayor poder de representacio´n. En efecto, todo semiplano es un
2
caso particular de una regio´n convexa, y un pol´ıgono convexo con suficientes lados puede
aproximar muchas regiones geom´etricas que no pueden ser descritas por una sola recta.
Por lo tanto,
H ⊊ H
1 2
en t´erminos intuitivos de expresividad.
(2) Adaptacio´n a formas geom´etricas complejas.
Tambi´en H puede adaptarse mejor a formas geom´etricas complejas. Un clasificador
2
lineal solo puede separar con una frontera recta, mientras que un pol´ıgono convexo per-
mite fronteras formadas por varios segmentos. Eso da mayor flexibilidad para ajustarse a
conjuntos positivos con geometr´ıa m´as rica.
(3) Clase que requiere m´as muestras.
Esperar´ıamos que H necesite ma´s muestras para generalizar bien. La razo´n es que una
2
clase ma´s expresiva puede ajustar mejor los datos de entrenamiento, pero tambi´en tiene
ma´s riesgo de sobreajuste. En lenguaje de complejidad, H deber´ıa tener una complejidad
2
mayor que H , y por eso su complejidad muestral ser´a ma´s grande.
1
(4) Por qu´e m´as expresiva no siempre significa mejor para aprender.
Que una clase sea m´as expresiva significa que puede representar m´as funciones objetivo,
pero eso no implica automa´ticamente que aprender con ella sea m´as fa´cil o mejor. Hay un
balance entre:

<!-- Página 2 -->
• error de aproximaci´on: una clase ma´s rica puede modelar mejor la realidad;
• error de estimaci´on: una clase ma´s rica puede ajustarse demasiado a la muestra.
Entonces, aunque H puede aproximar mejor formas complicadas, tambi´en puede elegir
2
hipo´tesis que se ven muy buenas en la muestra pero no generalizan bien. Por eso, una clase
demasiado grande puede empeorar el aprendizaje si no se cuenta con suficientes datos.
(5) Relaci´on con PAC learnable.
La idea de PAC learnable dice que una clase se puede aprender si existe un nu´mero
finito de muestras que garantice, con alta probabilidad, un error pequen˜o. Esa cantidad de
muestras depende de la complejidad de la clase de hipo´tesis.
En este contexto:
• H , al ser m´as simple, tiende a requerir menos muestras para cumplir una garant´ıa
1
PAC.
• H , al ser ma´s compleja, requerira´ ma´s muestras para obtener la misma precisio´n ε y
2
confianza 1−δ.
As´ı, PAC learnability formaliza la intuici´on de que no basta con que una clase sea ex-
presiva: tambi´en debe ser lo suficientemente controlada para que ERM generalice.

<!-- Página 3 -->
Pregunta 2. Sea
H = {h ,h ,h ,h },
1 2 3 4
con
L (h ) = 0.1, L (h ) = 0.2, L (h ) = 0.3.
D 2 D 3 D 4
Con h perfecta. Se toma una muestra i.i.d. de taman˜o m = 10.
1
(cid:0) (cid:1)
(1) Calcule Pr L (h ) = 0 para i = 1,2,3,4.
S i
(2) Interprete por qu´e una hip´otesis mala puede parecer perfecta en una muestra pequen˜a.
(3) Explique por qu´e eso puede inducir error en ERM.
(4) Calcule una cota para m (0.1,0.05) en el caso realizable, interprete el resultado.
H
(5) Compare el significado de las siguientes afirmaciones:
(a) “h parece perfecta en esta muestra”.
2
(b) “La clase H es PAC learnable con sample complexity m ”.
H
Solucio´n.
Recordemos que si L (h) = p, entonces la probabilidad de que h no cometa errores en una
D
muestra i.i.d. de taman˜o m es
P(L (h) = 0) = (1−p)m,
S
porque debe clasificar correctamente los m puntos de la muestra.
(1) C´alculo de Pr(L (h ) = 0).
S i
Como h es perfecta, L (h ) = 0. Entonces:
1 D 1
P(L (h ) = 0) = (1−0)10 = 1.
S 1
Para h :
2
P(L (h ) = 0) = (1−0.1)10 = 0.910 ≈ 0.3487.
S 2
Para h :
3
P(L (h ) = 0) = (1−0.2)10 = 0.810 ≈ 0.1074.
S 3
Para h :
4
P(L (h ) = 0) = (1−0.3)10 = 0.710 ≈ 0.0282.
S 4
(2) Por qu´e una hip´otesis mala puede parecer perfecta en una muestra pequen˜a.
Aunque una hip´otesis tenga error verdadero positivo, es posible que por azar no falle en
los pocos puntos observados. Por ejemplo, h tiene error verdadero 0.1, pero aun as´ı tiene
2
probabilidad
0.910 ≈ 0.35
de verse perfecta en una muestra de taman˜o 10. Es decir, en alrededor de un 35% de las
muestras, h no mostrar´ıa errores, aunque en realidad no sea perfecta.
2
(3) Por qu´e eso puede inducir error en ERM.
ERM elige una hipo´tesis con el menor error emp´ırico. Si una hip´otesis mala obtiene
L (h) = 0 por casualidad, entonces ERM podr´ıa escogerla, o al menos no distinguirla de
S
una hipo´tesis realmente buena. El problema es que ERM observa solo la muestra, no el
error verdadero L (h). Por eso, con muestras pequen˜as, el error emp´ırico puede ser una
D
estimacio´n poco confiable del error real.

<!-- Página 4 -->
(4) Cota para m (0.1,0.05) en el caso realizable.
H
En el caso realizable, para una clase finita H, una cota esta´ndar de complejidad muestral
para ERM es
(cid:18) (cid:19)
1 |H|
m (ε,δ) ≤ log .
H
ε δ
Aqu´ı:
|H| = 4, ε = 0.1, δ = 0.05.
Entonces
(cid:18) (cid:19)
1 4
m (0.1,0.05) ≤ log = 10log(80).
H
0.1 0.05
Usando logaritmo natural,
log(80) ≈ 4.382,
por lo que
m (0.1,0.05) ≤ 43.82.
H
En consecuencia, basta tomar por ejemplo
m (0.1,0.05) ≤ 44.
H
Interpretacio´n: con una muestra de taman˜o al menos 44, ERM garantiza, con prob-
abilidad al menos 0.95, encontrar una hipo´tesis con error a lo ma´s 0.1, siempre que el
problema sea realizable. Como aqu´ı m = 10, estamos por debajo de esa cota, as´ı que no
sorprende que hip´otesis malas puedan parecer muy buenas en la muestra.
(5) Comparacio´n entre las dos afirmaciones.
(a) “h parece perfecta en esta muestra” es una afirmaci´on emp´ırica y aleatoria. Solo
2
describe lo que ocurrio´ en una muestra particular. No implica que h tenga error
2
verdadero pequen˜o.
(b) “La clase H es PAC learnable con sample complexity m ” es una afirmaci´on uniforme
H
y te´orica. Dice que, para cualquier distribucio´n de datos y con suficientes muestras, el
algoritmo ERM generaliza bien con alta probabilidad.
En resumen, la primera afirmacio´n habla de un evento puntual en una muestra concreta;
la segunda habla de una garant´ıa general de aprendizaje va´lida para toda la clase H.

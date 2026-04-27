# Ay05 pauta

> **Archivo:** `Ay05_pauta.pdf`  
> **Carpeta:** `Ay5`

---

<!-- Página 1 -->
Pontificia Universidad Cato´lica de Chile, 2026-1
Profesor: V. Verdugo
Ayudantes: J. Cabello e I. Vergara
AYUDANT´IA 5
DIMENSIO´N VC Y CONVEXIDAD
IMT2260 TEOR´IA DE APRENDIZAJE AUTOMA´TICO
Pregunta 1. Considera la clase de hip´otesis
H = {h (x) = 1[x ∈ [a,b]] : a ≤ b},
1 a,b
es decir, la clase de indicadores de intervalos sobre R.
(a) Demuestra que la clase de subconjuntos de R que pueden representarse como unio´n de k
intervalos tiene dimensio´n VC igual a 2k.
(b) Considera la p´erdida emp´ırica 0-1 sobre la muestra
S = {(−1,1),(0,0),(1,1)}.
Definimos
1(cid:16) (cid:17)
L (a,b) = 1[h (−1) ̸= 1]+1[h (0) ̸= 0]+1[h (1) ̸= 1] .
S a,b a,b a,b
3
Demuestra que L no es una funcio´n convexa de los par´ametros (a,b) ∈ R2, incluso re-
S
stringida al conjunto factible
{(a,b) ∈ R2 : a ≤ b}.
(c) Calcula VCdim(H ) y prueba que, en consecuencia, H es PAC-aprendible como clase de
1 1
clasificacio´n binaria bajo p´erdida 0-1. Despu´es, explica por qu´e el apartado (b) implica
que el problema natural de ERM parametrizado por los extremos del intervalo (a,b) no es
convexo. Concluye aclarando por qu´e la no convexidad del problema no basta, en s´ı misma,
para afirmar que no pueda resolverse.

<!-- Página 2 -->
Pauta de (a). Sea
(cid:40) (cid:34) (cid:35) (cid:41)
k
(cid:91)
H = 1 x ∈ [a ,b ] : a ≤ b < a ≤ b < ··· < a ≤ b ,
k j j 1 1 2 2 k k
j=1
la clase de indicadores de uniones de k intervalos en R.
Queremos probar que
VCdim(H ) = 2k.
k
Vamos a demostrar que la dimensio´n VC es igual a 2k.
En primer lugar veamos que m (2k + 1) < 22k+1. Para ello, consideremos la muestra S =
H
(x ,...,x ), donde sin p´erdida de generalidad si i < j entonces x < x . Consideremos la
1 2k+1 i j
dicotom´ıa sobre esta muestra arbitraria que consiste en x = 1,x = 0,x = 1,x = 0,...,x =
1 2 3 4 2k
1,x = 0. Luego, para que una hipo´tesis genere cada t´ermino bien de la dicotom´ıa necesaria-
2k+1
mente deben existir ϵ ,ϵ > 0 tales que definen intervalos I (con i impar) que cumplen,
i1 i2 i
I = [x −ϵ ,x +ϵ ] ,i es impar, x +ϵ < x , x −ϵ > x
i i i1 i i2 i i2 i+1 i i1 i−1
Por construccio´n entonces solo puedo cubrir los k + 1 puntos que son 1 con la unio´n de k + 1
intervalos de este tipo lo que es imposible pues el conjunto de hip´otesis con el que se trabaja
corresponde a la unio´n de k intervalos. Mostrando as´ı que m (2k +1) < 22k+1.
H
Finalmente, falta mostrar que m (2k) = 22k. Para ver esto, consideremos una muestra arbitraria
H
S = (x ,...,x ) y f una dicotom´ıa arbitraria sobre S, (f(x ),...,f(x )). Luego, se puede ver
1 2k 1 2k
que f puede generar a los m´as k etiquetas que valen 1 en la muestra de manera tal que que se
encuentran separadas por un elemento etiquetado como 0. En este caso borde es claro ver que
tomando ϵ ,ϵ > 0 tales que x +ϵ < x , x −ϵ > x , entonces se tienen intervalos I que
i1 i2 i i2 i+1 i i1 i−1 i
cumplen,
I = [x −ϵ ,x +ϵ ] ,i es impar,
i i i1 i i2
Luego, es directo ver que la unio´n de estos intervalos puede generar esta dicotom´ıa. Para los otros
casos no bordes, es claro ver que existen m < k sucesiones seguidas de puntos etiquetados por 1.
Luego, para cada una de estas j ∈ {1,...,m} sucesiones podemos tomar el intervalo con extremos
en los puntos x´s m´ınimos y ma´ximos, i.e, los cuales para una sucesi´on j llamaeremos como xj
al m´ınimo x de la sucesi´on de 1´s etiquetados por f y x¯j al ma´ximo. Luego, considerando los
intervalos
I = [xj,x¯j] ∀j ∈ {1,...,m}
j
por construccio´n se tiene que cada sucecio´n de etiquetas que valen 1 de f se encuentra dentro de
estos intervalos, luego se encuntra en la unio´n de estos m intervalos. Para el resto de la muestra,
ma´s concretamente aquellos etiquetados como 0, basta con tomar intervalos lejanos a esos puntos
que encapsulen cualquier otro sector y no a los puntos que son 0 obteniendo as´ı que H aplasta a
cualquier muestra arbitraria de taman˜o 2k. □
Pauta de (b). Recordemos que
1(cid:16) (cid:17)
h (x) = 1[x ∈ [a,b]], L (a,b) = 1[h (−1) ̸= 1]+1[h (0) ̸= 0]+1[h (1) ̸= 1] ,
a,b S a,b a,b a,b
3
con dominio factible
D = {(a,b) ∈ R2 : a ≤ b}.

<!-- Página 3 -->
ParaprobarqueL noesconvexaenD, bastaencontrardospuntosfactibles(a ,b ),(a ,b ) ∈ D
S 1 1 2 2
y un λ ∈ (0,1) tales que
(cid:0) (cid:1)
L λ(a ,b )+(1−λ)(a ,b ) > λL (a ,b )+(1−λ)L (a ,b ).
S 1 1 2 2 S 1 1 S 2 2
Tomemos
(a ,b ) = (−1,−1), (a ,b ) = (1,1).
1 1 2 2
Ambos pertenecen a D porque −1 ≤ −1 y 1 ≤ 1.
Paso 1: calcular L (−1,−1).
S
Aqu´ı el intervalo es [−1,−1], luego
h (−1) = 1, h (0) = 0, h (1) = 0.
−1,−1 −1,−1 −1,−1
Comparando con las etiquetas deseadas (1,0,1), s´olo se comete error en x = 1. Por tanto
1
L (−1,−1) = .
S
3
Paso 2: calcular L (1,1).
S
Aqu´ı el intervalo es [1,1], luego
h (−1) = 0, h (0) = 0, h (1) = 1.
1,1 1,1 1,1
Comparando con (1,0,1), s´olo se comete error en x = −1. Entonces
1
L (1,1) = .
S
3
Paso 3: calcular el punto medio.
Con λ = 1,
2
1 1
(a ,b )+ (a ,b ) = (0,0),
1 1 2 2
2 2
que tambi´en pertenece a D.
Ahora el intervalo es [0,0], as´ı que
h (−1) = 0, h (0) = 1, h (1) = 0.
0,0 0,0 0,0
Comparando con (1,0,1), se cometen errores en los tres puntos. Luego
L (0,0) = 1.
S
Paso 4: violacio´n de convexidad.
Si L fuera convexa en D, deber´ıa cumplirse
S
1 1
L (0,0) ≤ L (−1,−1)+ L (1,1).
S S S
2 2
Pero
1 1 1 1 1 1 1
L (0,0) = 1 y L (−1,−1)+ L (1,1) = · + · = .
S S S
2 2 2 3 2 3 3

<!-- Página 4 -->
Como
1
1 > ,
3
la desigualdad de convexidad falla.
Concluimos que L no es convexa como funci´on de (a,b), incluso al restringirla al conjunto
S
factible
{(a,b) ∈ R2 : a ≤ b}.
□
Pauta de (c). Recordemos que
H = {h (x) = 1[x ∈ [a,b]] : a ≤ b}.
1 a,b
Esta es exactamente la clase de indicadores de unio´n de k intervalos en el caso k = 1. Por la parte
(a), la clase de uniones de k intervalos tiene dimensio´n VC igual a 2k. Luego, tomando k = 1,
obtenemos
VCdim(H ) = 2.
1
Ahora, por el teorema fundamental del aprendizaje estad´ıstico, toda clase de hipo´tesis binaria
con dimensi´on VC finita es PAC-aprendible bajo p´erdida 0-1. Como
VCdim(H ) = 2 < ∞,
1
se concluye que H es PAC-aprendible como clase de clasificacio´n binaria bajo p´erdida 0-1.
1
Por otra parte, en el apartado (b) se prob´o que la p´erdida emp´ırica
L (a,b)
S
no es convexa como funcio´n de los para´metros (a,b), incluso restringida al conjunto factible
{(a,b) ∈ R2 : a ≤ b}.
Por lo tanto, el problema natural de minimizaci´on emp´ırica del riesgo (ERM) parametrizado por
los extremos del intervalo,
minL (a,b),
S
a≤b
no es un problema convexo: el conjunto factible s´ı es convexo, pero la funci´on objetivo no lo es.
Sin embargo, que el ERM no sea convexo no significa que no pueda resolverse. S´olo indica que
esta parametrizacio´n no permite aplicar directamente las garant´ıas habituales de la optimizacio´n
convexa. Por otra parte, H sigue siendo PAC-aprendible porque tiene dimensi´on VC finita. Esto
1
muestra que la PAC-aprendibilidad y la estructura CLB describen aspectos distintos, aunque
complementarios. La primera concierne a la capacidad de generalizar, mientras que la segunda se
relaciona con la conveniencia computacional de la formulacio´n. □

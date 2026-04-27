# Ay04 pauta

> **Archivo:** `Ay04_pauta.pdf`  
> **Carpeta:** `Ay4`

---

<!-- Página 1 -->
Pontificia Universidad Cato´lica de Chile, 2026-1
Profesor: V. Verdugo
Ayudantes: J. Cabello e I. Vergara
AYUDANT´IA 4
DIMENSIO´N VC
IMT2260 TEOR´IA DE APRENDIZAJE AUTOMA´TICO
Pregunta 1. (Teorema No-Free-Lunch) Sea H un conjunto de hip´otesis de clasificaci´on sobre un
conjunto X, y sea un algoritmo que, dada una muestra etiquetada S de taman˜o m ≤ |X|, genera
2
una hip´otesis h . Demuestre que entonces, existe una funcio´n objetivo f : X → {−1,1} tal que
S
(cid:18) (cid:19)
1 1
Pr L (h ) ≥ ≥ .
D,f S
S 8 7
Demostracio´n:
Sea C ⊆ X un subconjunto cualquiera tal que |C| = 2m. Consideramos todas las funciones
posibles de C en {−1,1}; hay exactamente
T = 22m
tales funciones, que denotamos por f ,...,f .
1 T
Definimos una distribuci´on D sobre X uniforme sobre C, es decir,

1
 , si x ∈ C,
D(x) = 2m
0, si x ∈/ C.
Demostraremos primero que
1
max E [L (h )] ≥ .
1≤i≤T
S D,fi S
4
Como la distribuci´on es uniforme sobre C, una muestra de taman˜o m con reemplazo puede verse
como una m-tupla de elementos de C. Por lo tanto, existen
k = (2m)m
muestras posibles, todas con la misma probabilidad. Denotemos estas muestras por
S ,...,S .
1 k
Para cada funci´on objetivo f y cada muestra S , denotamos por hi a la hipo´tesis producida por
i j Sj
el algoritmo cuando recibe la muestra S etiquetada segu´n f .
j i
Entonces, para cada i,
k
1 (cid:88)
E [L (h )] = L (hi ).
S D,fi S k D,fi Sj
j=1

<!-- Página 2 -->
Promediando sobre todas las funciones f ,...,f , obtenemos
1 T
T T k
1 (cid:88) 1 (cid:88) 1 (cid:88)
E [L (h )] = L (hi ).
T S D,fi S T k D,fi Sj
i=1 i=1 j=1
Intercambiando el orden de sumacio´n,
(cid:32) (cid:33)
T k k T
1 (cid:88) 1 (cid:88) 1 (cid:88) 1 (cid:88)
L (hi ) = L (hi ) .
T k D,fi Sj k T D,fi Sj
i=1 j=1 j=1 i=1
Fijemos ahora una muestra S . Como la muestra es con reemplazo, S no es necesariamente un
j j
subconjunto de C, sino una m-tupla o multiconjunto. Definimos entonces el conjunto de puntos
de C no observados en la muestra:
U := {x ∈ C : x no aparece en la muestra S }.
j j
La muestra S tiene taman˜o m, por lo que contiene a lo ma´s m puntos distintos de C. Como
j
|C| = 2m, se sigue que
|U | ≥ 2m−m = m.
j
Recordemos que, para cualquier hipo´tesis h,
1 (cid:88)
L (h) = 1[f (x) ̸= h(x)].
D,fi
2m
i
x∈C
Tomemos ahora un punto fijo x ∈ U . Como x no aparece en la muestra S , si emparejamos
j j
las funciones f en pares (f ,f′) que coinciden en todos los puntos de C salvo en x, entonces
i i i
ambas inducen exactamente la misma muestra etiquetada sobre S . En consecuencia, el algoritmo
j
produce la misma hipo´tesis:
hi = hi′ .
Sj Sj
Pero como f (x) ̸= f′(x), en cada par al menos una de las dos funciones debe discrepar con la
i i
hipo´tesis en el punto x. Por lo tanto,
T
1 (cid:88) 1
1[f (x) ̸= hi (x)] = .
T i Sj 2
i=1
Usando esto, obtenemos una cota inferior para el error promedio sobre todas las funciones,
manteniendo fija la muestra S :
j
T T
1 (cid:88) 1 (cid:88) 1 (cid:88)
L (hi ) = 1[f (x) ̸= hi (x)].
T D,fi Sj T 2m i Sj
i=1 i=1 x∈C
Intercambiando nuevamente las sumas,
T T
1 (cid:88) 1 (cid:88) 1 (cid:88)
L (hi ) = 1[f (x) ̸= hi (x)].
T D,fi Sj 2m T i Sj
i=1 x∈C i=1

<!-- Página 3 -->
Si restringimos la suma solamente a los puntos no observados U , obtenemos
j
T T
1 (cid:88) 1 (cid:88) 1 (cid:88)
L (hi ) ≥ 1[f (x) ̸= hi (x)].
T D,fi Sj 2m T i Sj
i=1 x∈Uj i=1
Como para cada x ∈ U el promedio interno vale 1/2, se sigue que
j
T
1 (cid:88) 1 (cid:88) 1 |U |
L (hi ) ≥ = j .
T D,fi Sj 2m 2 4m
i=1 x∈Uj
Y como |U | ≥ m,
j
T
1 (cid:88) m 1
L (hi ) ≥ = .
T D,fi Sj 4m 4
i=1
Como esto vale para toda muestra S , al promediar sobre j concluimos que
j
(cid:32) (cid:33)
k T
1 (cid:88) 1 (cid:88) 1
L (hi ) ≥ .
k T D,fi Sj 4
j=1 i=1
Por la igualdad obtenida antes,
T
1 (cid:88) 1
E [L (h )] ≥ .
T
S D,fi S
4
i=1
En particular, debe existir al menos un´ındice i∗ tal que
1
E [L (h )] ≥ .
S D,f i∗ S 4
Definimos f := f .
i∗
Ahora sea
Z := L (h ).
D,f S
Entonces 0 ≤ Z ≤ 1 y E[Z] ≥ 1. Para cualquier a ∈ [0,1], como Z ≤ 1, se tiene
4
E[Z] ≤ a Pr(Z < a)+1·Pr(Z ≥ a).
Como Pr(Z < a) = 1−Pr(Z ≥ a), esto implica
E[Z] ≤ a(1−Pr(Z ≥ a))+Pr(Z ≥ a) = a+(1−a)Pr(Z ≥ a).
Despejando,
E[Z]−a
Pr(Z ≥ a) ≥ .
1−a
Tomando a = 1 y usando que E[Z] ≥ 1, obtenemos
8 4
(cid:18) 1 (cid:19) (cid:18) 1 (cid:19) 1 − 1 1/8 1
Pr L (h ) ≥ = Pr Z ≥ ≥ 4 8 = = .
S D,f S 8 8 1− 1 7/8 7
8

<!-- Página 4 -->
Por lo tanto, existe una funcio´n objetivo f : X → {−1,1} tal que
(cid:18) (cid:19)
1 1
Pr L (h ) ≥ ≥ .
D,f S
S 8 7
Pregunta 2.
Demuestre que la dimensi´on VC de la clase de hipo´tesis definida sobre R por las uniones de k
intervalos, para k ≥ 1 es 2k.
Respuesta:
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
cualquier muestra arbitraria de taman˜o 2k.

<!-- Página 5 -->
Pregunta 3.
Sea X = {0,1}n el hipercubo en n dimensiones. Para un conjunto I ⊆ {1,...,n}, defina h : X →
I
{0,1} de tal forma que si x¯ = (x ,...,x ) ∈ {0,1}n, entonces
1 n
(cid:16)(cid:88) (cid:17)
h (x¯) := x mod 2.
I i
i∈I
¿Cua´l es la dimensi´on VC del conjunto de hipo´tesis {h | I ⊆ {1,...,n}} sobre X?
I
Respuesta:
La dimensi´on VC del conjunto H := {h | I ⊆ {1,...,n}} sobre X es n. Para ver esto veamos
I
≤ n,n ≥ por separado.
• Por demostrar: VC(H) ≥ n. Sea {x¯ ,x¯ ,...,x¯ } una muestra de taman˜o n donde
1 2 n
x¯ = (0,0,...,0,1,0,...,0) que vale 1 u´nicamente en la posici´on i-´esima. Luego, sea
i
f((x¯ ,x¯ ,...,x¯ )) → {0,1}n una dicotom´ıa arbitraria sobre {x¯ ,x¯ ,...,x¯ }. Luego, se
1 2 n 1 2 n
˜
puede ver que esta dicotom´ıa arbitraria es alcanzable con h ∈ H tal que, I := {i ∈
I˜
{1,...,n : f(x¯ ) = i} esto pues, si:
i
– f(x¯ ) = 1, entonces
j
 
(cid:88)
h I˜ (x¯ j ) =  xi j mod2
i∈I˜
y como x¯i es igual a 1 u´nicamente en i = j y j ∈ I ˜ (por definicio´n de I ˜ ), obtenemos
j
as´ı que
 
(cid:88)
h I˜ (x¯ j ) =  xi j mod2 = 1mod2 = 1
i∈I˜
– f(x¯ ) = 0, entonces
j
 
(cid:88)
h I˜ (x¯ j ) =  xi j mod2
i∈I˜
y como x¯i es igual a 1 u´nicamente en i = j y j ∈/ I ˜ (por definicio´n de I ˜ ), obtenemos
j
as´ı que
 
(cid:88)
h I˜ (x¯ j ) =  xi j mod2 = 0mod2 = 0
i∈I˜
Mostrando as´ı que cualquier dicotom´ıa arbitrar´ıa sobre esta muestra espec´ıfica de taman˜o
n es alcanzable por hipo´tesis en H, luego se tiene que m (n) = 2n, probando as´ı que
H
VC(H) ≥ n.
• Por demostrar: VC(H) ≤ n, i.e, H no aplasta a ninguna muestra de taman˜o n+1.
EsclaroverquetodoI ⊆ {1,...,n}defineunafunci´ondiferenteenelconjuntoH. Luego,se
tienenaloma´s2n funcionesposiblesenH.Luego,comom (n+1) = max |H(x¯ ,...,x¯ )|
H x¯1,...,x¯n+1 1 n+1
y como existen a lo ma´s 2n funciones enH, entoncespara una muestrax¯ ,...,x¯ cualquiera
1 n
se pueden generar a lo m´as 2n dicotom´ıas distintas, por lo que nunca se van a poder generar

<!-- Página 6 -->
2n+1 dicotom´ıas en una muestra de taman˜o n+1 (lo que corresponder´ıa a aplastar la mues-
tra), i.e, m (n) < 2n+1.
H
Se puede ver esto de manera m´as clara por contradiccio´n, supongamos que m (n) = 2n+1,
H
luego existe una muestra (x¯ ,...,x¯ ) tal que |H(x¯ ,...,x¯ )| = 2n+1, luego para cada
1 n+1 1 n+1
dicotom´ıa posible que llamaremos a ,i ∈ {1,...2n+1} existe una hip´otesis h tal que la
i i
genera. Luego, podemos definir una funcio´n f : H → H(x¯ ,...,x¯ ) que a cada hip´otesis
1 n+1
h la asocia a su dicotom´ıa a , como sabemos que |H| = 2n y |H(x¯ ,...,x¯ )| = 2n+1,
i i 1 n+1
entonces f no puede ser inyectiva, i.e, necesariamente existe una hipo´tesis h que genera
j∗
dos dicotom´ıas a ,a en H(x¯ ,...,x¯ ), sin embargo sabemos que estas dos dicotom´ıas
1j∗ 2j∗ 1 n+1
son distintas (pues |H(x¯ ,...,x¯ )| = 2n+1), por lo que llegamos a que
1 n+1
a = f(h ) = a ̸= a
1j∗ j∗ 2j∗ 1j∗
llegando as´ı claramente a una contradicci´on.

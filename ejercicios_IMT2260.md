# Ejercicios – IMT2260 Teoría de Aprendizaje Automático

Pontificia Universidad Católica de Chile, 2026-1  
Profesor: V. Verdugo

---

## Semana 2: RIESGO EMP´IRICO Y CLASES FINITAS

Ejercicio 1. Pruebequebajoelsupuestoderealizaci´on, conprobabilidad1, tenemosqueL (h⋆) =
S
0, donde S es un conjunto de entrenamiento tal que S ∼ Dm y etiquetado segu´n f. En particular,
X
concluya que L (h ) = 0 con probabilidad 1.
S S
En lo que viene, y como es usual en el enfoque de aprendizaje estad´ıstico, supondremos que en
un conjunto de entrenamiento S, los valores de S han sido generados de acuerdo a la distribucio´n
X
D, y todos ellos de manera independiente. Formalmente, tenemos que cada elemento del dominio
se obtiene de manera i.i.d. de acuerdo a D, y denotaremos esta distribuci´on producto por Dm. En
ese sentido, y como S es aleatorio, tenemos que el error de generalizacio´n L (h ) del predictor
D,f S
ERM es una variable aleatoria. En particular, estamos interesados en la probabilidad de samplear
un conjunto de entrenamiento S para el cual L (h ) es pequen˜o con probabilidad 1−δ, donde
D,f S
idealmente δ ∈ (0,1) es un valor cercano a cero. A la probabilidad 1−δ la llamaremos confianza.
3
Por otro lado, tampoco es realista esperar que el error de generalizacio´n sea cero, pero si es
posible que el learner trate de acotar el error de generalizacio´n por cierto valor ε, idealmente
tambi´en pequen˜o. Al valor ε lo llamamos precisi´on. Mientras m´as pequen˜o el valor de ε, mayor es
la precisi´on. En ese sentido, la tarea de aprendizaje habra´ sido exitosa en t´erminos de precisi´on
si es que L (h ) ≤ ε. En el siguiente teorema mostraremos que si el taman˜o del conjunto
D,f S
de entrenamiento es suficientemente grande (como funci´on del taman˜o del conjunto H) entonces
un predictor en ERM tendra´ muy buena precisio´n con suficiente confianza. Recordemos que
H
h ∈ ERM .
S H

## Semana 3: PAC LEARNING

Ejercicio 1. Sea H una clase de hip´otesis para una tarea de aprendizaje donde X = {0,1}.
Suponga que H es PAC learnable y sea m la funci´on de sample complexity. Pruebe que m es
H H
una funci´on decreciente en cada uno de sus para´metros ε y δ.
2. Convergencia Uniforme es Suficiente para Aprender
Recordemos que en el enfoque ERM, dado un conjunto de entrenamiento S, el learner evalua
para cada predictor h el riesgo emp´ırico y retorna aquel que minimiza este valor. Idealmente,
este predictor tendr´a bajo error de generalizaci´on y en ese caso el learner habra´ resuelto la tarea
de aprendizaje de manera exitosa. Luego, para que este approach sea satisfactorio, es suficiente
asegurar que la funcio´n de riesgo emp´ırico de cada predictor h es una buena aproximacio´n del
error de generalizaci´on. Es decir, que uniformemente sobre los predictores de la clase H, el riesgo
emp´ırico sea una buena aproximaci´on del error de generalizacio´n.
Definicio´n 4. Sea H una clase de hip´otesis para una tarea de aprendizaje con funci´on de p´erdida
ℓ y distribuci´on D en el dominio Z. Diremos que un conjunto S ⊆ Z es ε-representativo si para
todo predictor h ∈ H tenemos que |L (h)−L (h)| ≤ ε.
S D
En el lema siguiente veremos que si un conjunto es suficientemente representativo entonces el
enfoque ERM esta´ garantizado de retornar un buen predictor.

Ejercicio 2. Suponga que tenemos una funcio´n de p´erdida ℓ tal que ℓ ≤ M. Pruebe que en este
caso se tiene el Teorema 1 con una sample complexity de a lo m´as
2M2
log(2|H|/δ).
ε2

## Semana 4: LA CLASE DE SEMIESPACIOS

Ejercicio 1. Suponga que A es una matriz sim´etrica no invertible. Pruebe que inversa de Moore-
Penrose de A es A+ = VD+V⊤ donde A = VDV⊤ es la descomposici´on espectral de A y D+ es la
matriz definida por D+ = 0 si D = 0, D+ = 1/D si D > 0 y cero en cualquier otro caso.
ii ii ii ii ii
3.
Regresio´n Log´ıstica
En regresio´n log´ıstica la tarea de aprendizaje es similar al caso de regresio´n lineal, con algunas
diferencias que detallamos a continuaci´on. En este caso el dominio es X = Rd y las etiquetas son
Y = [0,1]. Interpretaremos el valor de una etiqueta α ∈ [0,1] como la probabilidad de que un
elemento del dominio sea etiquetado como 1. De cierta forma, podemos interpretar la regresi´on
log´ıstica como una forma de relajaci´on del problema de clasificacio´n binaria. En este caso, la clase
de predictores corresponde a
(cid:110) (cid:111)
H = ϕ (h ) : w ∈ Rd+1 ,
log sig w
donde h (z) = ⟨w,z⟩ para todo z ∈ Rd+1, y la funcio´n ϕ : R → [0,1] se define por
w sig
1
ϕ (α) = .
sig 1+e−α
5
Notemos que cuando ⟨w,(x,1)⟩ es grande, tenemos que ϕ (⟨w,(x,1)⟩) ≈ 1, mientras que si
sig
⟨w,(x,1)⟩ es negativo con valor abosluto grande, tenemos que ϕ (⟨w,(x,1)⟩) ≈ 0. Es decir, en
sig
estos caso tenemos que la predicci´on de acuerdo a esta familia es muy cercana al valor que entrega
un predictor lineal en clasificaci´on binaria. Sin embargo, cuando ⟨w,(x,1)⟩ ≈ 0, tenemos que
ϕ (⟨w,(x,1)⟩) ≈ 1/2. Interpretamos este valor como que el valor que entrega el predictor lineal
sig
no es lo suficientemente decisivo como para decidir si etiquetar un elemento como −1 o 1, y por
lo tanto es razonable pensar que con probabilidad ≈ 1/2 vale 1.
La funci´on de p´erdida que usaremos en regresio´n log´ıstica est´a por
(cid:16) (cid:17)
ℓ(h ,z,y) = log 1+exp(−y⟨w,z⟩) .
w
Notemosqueestevalores≈ 0cuandoy⟨w,z⟩esgrande. Luego,dadounconjuntodeentrenamiento
S = {(x ,y ),...,(x ,y )}, el predictor ERM est´a dado por el problema de optimizacio´n
1 1 m m
m
(cid:88) (cid:16) (cid:17)
min log 1+exp(−y ⟨w,(x ,1)⟩) .
i i
w∈Rd+1
i=1

## Semana 5: DIMENSIO´N DE VAPNIK-CHERVONENKIS

Ejercicio 1. De un ejemplo de clase finita con taman˜o arbitrariamente grande, pero con dimensio´n
de VC igual a 1.
2. Teorema Fundamental del Aprendizaje Estad´ıstico
El siguiente teorema justamente caracteriza cuando una clase de hipo´tesis para tareas de clasi-
ficacio´n binaria es PAC learnable o no.
3

Ejercicio 2. Considere a ≥ 1 y b ≥ 0. Pruebe que si x ≥ 4alog(2a)+2b entonces x ≥ alog(x)+b.
Observemos que 2dlog(2m/d)/m ≤ δ2ε2 si y solo si
2dlog(2em/d) 2dlog(2e/d) 2dlog(m)
m ≥ ≥ + .
δ2ε2 δ2ε2 δ2ε2
Consideremos x = m, b = 2dlog(2e/d)/(δ2ε2) y a = 2d/(δ2ε2). Luego, usando la desigualdad del
Ejercicio 1, nos basta considerar
(cid:8) (cid:0) (cid:1) (cid:9)
m ≥ max d,(d/2)e16/d−1,8d/(δ2ε2)log 4d/(δ2ε2) +4dlog(2e/d)/(δ2ε2) ,
para que |L (h)−L (h)| ≤ ε con probabilidad de al menos 1−δ, donde S es un sample i.i.d de
S D
taman˜o m y distribuido de acuerdo a D.
Demostraci´on del Lema 1. Consideremos un conjunto C = {c ,...,c } con m ≥ d+1. Dado que
1 m
la dimensio´n de VC es igual a d, cualquier subconjunto que tomemos en C cuyo taman˜o sea mayor
que d no es aplastado por la clase H. Luego, el nu´mero de subconjuntos de C que son aplastados
por la clase H es lo ma´s
d (cid:18) (cid:19)
(cid:88) m (cid:16)em(cid:17)d
≤ .
i d
i=0
Luego, para probar el lema nos basta demostrar que el taman˜o de H es menor o igual el nu´mero
C
de subconjuntos de C que son aplastados por la clase H. Demostraremos esto por induccio´n.
Notemos que cuando m = 1, el cardinal de H es igual a 2 si es que H aplasta al singleton {c },
C 1
y por lo tanto ene ste caso se tiene la igualdad. Supongamos ahora que se tiene para la propiedad
para todo conjunto C de taman˜o k < m y probemos que se tiene cuando C tiene taman˜o m. Por
simplicidad, dada una restriccio´n h de un predictor h ∈ H, representaremos h de forma vectorial
C C
a trav´es de h⋆ = (h(c ),...,h(c )). Denotamos por H⋆ = {h⋆ : h ∈ H }. Consideremos C′ =
C 1 m C C C C
{c ,c ,...,c } y consideremos los conjuntos Q = {y = (y ,...,y ) : (1,y) ∈ H⋆ o (0,y) ∈ H⋆},
2 3 m 0 2 m C C
y Q = {y = (y ,...,y ) : (1,y) ∈ H⋆ y (0,y) ∈ H⋆}. Luego, tenemos que |H | = |Q |+|Q |.
1 2 m C C C 0 1

Ejercicio 3. Verifique que |H | = |Q |+|Q |.
C 0 1
Por otro lado, tenemos que Q = H⋆ , y por lo tanto del paso inductivo tenemos que
0 C′
|Q | = |H⋆ | ≤ |{B ⊆ C′ : H aplasta B}|
0 C′
= |{B ⊆ C : c ∈/ B y H aplasta B}|.
1
5
Consideremos la clase H ⊆ H tal que para todo h ∈ H existe h ∈ H satisfaciendo h(c ) = g(c )
j j
para todo j ∈ {2,...,m} y h(c ) ̸= g(c ). Es decir, para cualqueir predictor en H existe otro que
1 1
⋆
coincide con h en C′, pero difieren en c . Luego, tenemos que Q = H .
1 1 C′
⋆

Ejercicio 4. Verifique que Q = H .
1 C′
Luego, usando el paso inductivo tenemos que
|Q | = |H ⋆ | ≤ |{B ⊆ C′ : H aplasta B}|
1 C′
= |{B ⊆ C : c ∈ B y H aplasta B}|.
1
Luego, concluimos que
|H | = |Q |+|Q | ≤ |{B ⊆ C : c ∈/ B y H aplasta B}|+|{B ⊆ C : c ∈ B y H aplasta B}|
C 0 1 1 1
= |{B ⊆ C : H aplasta B}|,
concluyendo asi la demostraci´on del lema. □
2.1. Demostraci´on del Lema 2. Para demostrar el lema, probaremos que
(cid:18) (cid:19) (cid:112)
4+ logτ (2m)
(2) E max|L (h)−L (h)| ≤ √ H .
S∼Dm S D
h∈H 2m
Notemos que esto es suficiente para concluir el lema, puesto que gracias a la desigualdad de Markov
tenemos que la probabilidad de que exista algu´n predictor h ∈ H que no satisface (2) es menor o
igual a
(cid:18) (cid:19)
1
√ ·E max|L (h)−L (h)| ≤ δ.
S∼Dm S D
4+ lo
√
gτH(2m) h∈H
δ 2m

Ejercicio 5. Pruebe que
(cid:32) (cid:12) (cid:12)(cid:33)
(cid:18) (cid:19) 1 (cid:12)(cid:88) m (cid:12)
E max|L (h)−L (h)| ≤ E E sup (cid:12) σ (ℓ(h,S )−ℓ(h,S′))(cid:12) ,
S∼Dm h∈H S D S,S′∼Dm σ∼Um h∈H m (cid:12) (cid:12) i i i (cid:12) (cid:12)
i=1
donde U es la distribucio´n uniforme sobre {−1,1}. Hint: Use la desigualdad de Jensen, m´as de
una vez si es necesario.
Usaremos la desigualdad probada en el Ejercicio 5 para ver como concluir el teorema. Fijemos
S y S′, y denotemos por C = S ∪S′ la uni´on de los elementos del dominio que aparecen en S y
X X
S′. Luego, tenemos que
(cid:12) (cid:12) (cid:12) (cid:12)
1 (cid:12)(cid:88) m (cid:12) 1 (cid:12)(cid:88) m (cid:12)
sup (cid:12) σ (ℓ(h,S )−ℓ(h,S′))(cid:12) = max (cid:12) σ (ℓ(h,S )−ℓ(h,S′))(cid:12).
h∈H m (cid:12) (cid:12) i i i (cid:12) (cid:12) h∈HC m (cid:12) (cid:12) i i i (cid:12) (cid:12)
i=1 i=1
Fijemos h ∈ H y consideremos la variable aleatoria
C
m
(cid:88)
Θ = σ (ℓ(h,S )−ℓ(h,S′)).
h i i i
i=1
6 IMT2260 TEOR´IA DE APRENDIZAJE AUTOMA´TICO
Notemos que E (σ (ℓ(h,S )−ℓ(h,S′))) = 0 para todo i ∈ {1,...,m}, son variables aleatorias
σ∼Um i i i
independientes y todas toman valores en el intervalo [−1,1]. Luego, gracias a la desigualdad de
Hoeffding tenemos que
P (|Θ | > ρ) ≤ 2exp(−2mρ2)
σ∼Um h
para todo ρ > 0. Gracias a la cota de la uni´on tenemos entonces que
(cid:18) (cid:19)
(3) P max |Θ | > ρ ≤ 2|H |exp(−2mρ2)
σ∼Um h C
h∈HC
para todo ρ > 0.

Ejercicio 6. Sea X una variable aleatoria y consideremos w > 0 y v ≥ e tales que para todo ρ ≥ 0
√
se tiene que P(|X| > ρ) ≤ 2vexp(−ρ2/w2). Entonces, tenemos que E(|X|) ≤ w(4+ logv).
√
Luego, usando (3) y la desigualdad del Ejercicio anterior con z = 0, v = |H | y w = 1/ 2m,
C
tenemos que
√
(cid:18) (cid:19) (cid:112)
2+ logH 4+ logτ (2m)
E max |Θ | ≤ √ C ≤ √ H ,
σ∼Um h
h∈HC 2m 2m
de donde se concluye el teorema.

## Semana 6: APRENDIZAJE CONVEXO

Ejercicio 1. Pruebe que M y S son funciones convexas.
Gracias a lo anterior, dado x ∈ Rd e y ∈ R, tenemos que la funcio´n q(w) = (⟨w,x⟩ − y)2 es
convexapuestoquecorrespondealacomposicio´ndelafunci´onconvexag(a) = a2 ylafuncio´nlineal
af´ın h(w) = ⟨w,x⟩−y. Recordemos que este era justamente el objetivo para el caso de regresi´on
lineal con funcio´n de p´erdida dada por el error cuadra´tico. Por otro lado, gracias a la misma
propiedad, dado x ∈ Rd e y ∈ {−1,1}, tenemos que la funci´on q(w) = log(1+exp(−y⟨w,x⟩)) es
convexa puesto que corresponde a la composicio´n de la funci´on convexa g(a) = log(1+exp(a)) y
la funci´on lineal afin h(w) = −y⟨w,x⟩. Este es justamente el objetivo para el caso de regresi´on
log´ıstica.
1
2 IMT2260 TEOR´IA DE APRENDIZAJE AUTOMA´TICO
Definicio´n 1. Diremos que una funci´on f : Rd → Rk es ρ-Lipschitz sobre un conjunto C ⊆ Rd is
para todo w,z ∈ Rd se tiene que ∥f(w)−f(z)∥ ≤ ρ∥w−z∥.
A grandes rasgos, una funcio´n es Lipschitz si la variacio´n de la funci´on entre dos puntos del
dominio se mantiene bajo control. En particular, una funci´on f que sea diferenciable y tal que
∥∇f(x)∥ ≤ ρ para todo x ∈ C, entonces f es ρ-Lipschitz sobre C. Por ejemplo, si consideramos la
funcio´n f : Rd → R dada por f(w) = ⟨v,w⟩+b con v ∈ Rd y b ∈ R, entonces para todo w,z ∈ Rd
gracias a la desigualdad de Cauchy-Schwartz se tiene que
|f(w)−f(z)| = |⟨v,w−z⟩| ≤ ∥v∥·∥w−z∥,
y por lo tanto f es ∥v∥-Lipschitz. En otro ejemplo, consideremos la funci´on f : R → R tal que
f(x) = log(1+exp(x)). Para todo x ∈ R tenemos que
exp(x)
f′(x) = ≤ 1,
1+exp(x)
y por lo tanto f es 1-Lipschitz. En general, supongamos que tenemos dos funciones g y g , que
1 2
son ρ -Lipschitz y ρ -Lipschitz, respectivamente. Entonces, la composicio´n g ◦g (suponiendo que
1 2 1 2
g ,g tienen dominio y recorrido de forma que la composici´on esta´ bien definida) es ρ ρ -Lipschitz.
1 2 1 2

Ejercicio 2. Pruebe que g ◦g es ρ ρ -Lipschitz.
1 2 1 2
Definicio´n 2. Diremos que una funci´on diferenciable f : Rd → R es β-suave si el gradiente ∇f
es β-Lipschitz, es decir, para todo w,z ∈ Rd tenemos que
∥∇f(w)−∇f(z)∥ ≤ β∥w−z∥.
Es posible probar que cuando una funci´on diferenciable f : Rd → R es β-suave entonces para
todo w,z ∈ Rd se tiene que
β
(1) |f(w)−f(z)−⟨∇f(z),w−z⟩| ≤ ∥w−z∥2.
2
Por ejemplo, la funci´on g(a) = a2 es 2-suave, puesto que g′(a) = 2a y entonces tenemos que
|g′(a)−g′(b)| = 2|a−b|.

Ejercicio 3. Pruebe que la funcio´n f(x) = log(1+exp(x)) es 1-suave.
4
La suavidad de una funci´on, en conjunto con su positividad, implica una propiedad que nos
sera´ de utilidad m´as adelante. Supongamos que f es β-suave y no-negativa. Consideremos en (1)
w = z −(1/β)∇f(z). Entonces, tenemos que
1 β 1 1
f(w) ≤ f(z)− ⟨∇f(z),∇f(z)⟩+ · ∥∇f(z)∥2 = f(z)− ∥∇f(z)∥2,
β 2 β2 2β
y como f es no negativa entonces concluimos que ∥∇f(z)∥2 ≤ 2βf(z) para todo z ∈ Rd. Una
funcio´n f que satisface esta propiedad con β = γ/2 diremos que es γ-autoacotada.

Ejercicio 4. Considere una funci´on g : R → R que es β-suave, y considere la funcio´n f : Rd → R
tal que f(w) = g(⟨w,x⟩+b) para algu´n x ∈ Rd y b ∈ R. Pruebe que f es β∥x∥2-suave, y cuando
g es no-negativa concluya que f es 2β∥x∥2-autoacotada.
3
1. Problemas de Aprendizaje Convexo
Hasta el momento, la clase de hipo´tesis H de una tarea de aprendizaje ha estado descrita a
trav´es de un conjunto de funciones desde el dominio X hacia el conjunto de etiquetas Y. Sin
embargo, muchas veces es posible representar, o parametrizar, la clase H mediante un subconjunto
en el espacio euclidiano. Por ejemplo, en el caso de regresio´n lineal en Rd, para el caso homog´eneo
tenemos que la clase de hip´otesis H corresponde a las funciones f (x) = ⟨w,x⟩ con w ∈ Rd. Es
w
decir, H esta´ en correspondencia con Rd. Esto motiva la siguiente definici´on de un problemas de
aprendizaje convexo.
Definicio´n 3. Un problema de aprendizaje convexo es una tupla (H,Z,ℓ) donde H es un conjunto
convexo y para todo z ∈ Z tenemos que la funci´on g : H → R definida por g (h) = ℓ(h,z) es
z z
convexa.
Por ejemplo, en el caso de regresio´n lineal tenemos que Z = X × Y = Rd+1, H = Rd y
ℓ(w,(x,y)) = (⟨w,x⟩−y)2. Este problema es convexo gracias a que ℓ(·,(x,y)) es la composici´on de
una funcio´n convexa y una lineal af´ın. En particular, si tenemos un problema de aprendizaje con-
vexo, un predictor ERM puede ser encontrado resolviendo un problema de optimizaci´on convexa.
En efecto, para encontrar un predictor ERM debemos resolver el problema
m
1 (cid:88)
min ℓ(h,z ),
i
h∈H m
i=1
donde {z ,...,z } ⊆ Z es un conjunto de entrenamiento de taman˜o m. Dado que ℓ(·,z ) es
1 m i
convexa para todo i ∈ {1,...,m} concluimos que tambi´en su suma es una funcio´n convexa y
por lo tanto el problema de optimizaci´on tiene una funci´on objetivo convexa, y conjunto factible
convexo.
Anteriormente estudiamos PAC learnability en el contexto de problemas de clasificacio´n. Vimos
que tener VC dimension finita era suficiente para garantizar que la tarea de aprendizaje es exitosa.
En el contexto convexo, una pregunta natural que surge es si es posible garantizar PAC learning
para problemas de aprendizaje convexo. Veremos que la convexidad por si sola no es suficiente
para garantizarlo. Consideremos la tarea de aprendizaje de regresio´n lineal homog´eneo en d = 1,
es decir, H = R, y ℓ(w,x,y) = (wx − y)2. Supongamos que existe un algoritmo A determinista
que para un conjunto de entrenamiento S calcula un predictor A(S) = w y resuelve de manera
exitosa la tarea de aprendizaje, y sea m la funcio´n de sample complexity. Consideremos ε = 1/100,
δ = 1/2, sea m ≥ m(ε,δ) y consideremos γ = log(10/9)/2m. Lo que haremos ser´a construir dos
distribuciones D y D tal que el algoritmo falla en la tarea de aprendizaje para una de ellas, lo cual
1 2
contradice que sea un PAC learner exitoso. Consideremos los ejemplos s = (1,0) y s = (γ,−1).
1 2
La distribucio´n D tiene soporte {s ,s } donde D(s ) = γ y D(s ) = 1 − γ. Por otro lado, D
1 1 2 1 2 2
se soporta u´nicamente en el ejemplo s . Primero observemos que para ambas distribuciones, la
2
probabilidad de que los m ejemplos de un conjunto de entrenamiento sean iguales a s es de al
2
menos 0.9. En efecto, para D esto es directo, mientras que para D esta´ probabilidad es de al
2 1
menos
(1−γ)m ≥ exp(−2γm) = 0.9,
4 IMT2260 TEOR´IA DE APRENDIZAJE AUTOMA´TICO
donde la primera desigualdad viene de que 1−x ≥ exp(−2x) cuando x ∈ (0,0.5). Notemos adem´as
que los errores de generalizacio´n para cada distribuci´on esta´n dados por
L (w) = w2γ +(wγ +1)2(1−γ),
D1
L (w) = (wγ +1)2.
D2
Entonces supongamos primero que al recibir los m ejemplos s el algoritmo A calcula un valor
2
w < −1/(2γ). Luego, en este caso tenemos
L (w) ≥ w2γ ≥ 1/(4γ).
D1
Pero por otro lado, tenemos que
minL (w) ≤ L (0) = 1−γ.
w∈R
D1 D1
Luego, en este caso vemos que el error cometido por el algoritmo es al menos 1/(4γ)−(1−γ) >
ε = 1/100 para todo m. Ahora supongamos que el algoritmo calcula un predictor w ≥ −1/(2γ).
En este caso tenemos que L (w) ≥ 1/4, pero el m´ınimo error de generalizacio´n posible es igual a
D2
0. Luego, esto contradice que A sea un PAC learner exitoso puesto que probamos que en cualquier
caso existe una distribucio´n donde falle.

## Semana 7: REGULARIZACIO´N Y ESTABILIDAD

Ejercicio 1. Pruebe que w⋆ la soluci´on o´ptima al problema de RLM.
4. Estabilidad previene Overfitting
Recordemos que el overfitting es la situacio´n en que el error emp´ırico esta´ lejos del error de
generalizacio´n, lo cual dan˜a la calidad del aprendizaje. En lo que viene veremos una condicio´n que
nos permite asegurar que bajo ciertas condiciones el predictor RLM no cae en overfitting. Dado
un algoritmo A, la cantidad de inter´es es
E (L (A(S))−L (A(S))).
S∼Dm D S
Usando propiedades de la esperanza y de que S es un sample i.i.d. de acuerdo a D, es posible
probar que
(1) E (L (A(S))−L (A(S))) = E (cid:0) ℓ(A(Si),z )−ℓ(A(S),z ) (cid:1) ,
S∼Dm D S (S,z′)∼Dm+1 i i
i∼Um
donde Si = (z ,...,z ,z′,z ,...,z ). Es decir, el valor esperado de la diferencia entre el error
1 i−1 i+1 m
emp´ıricoyelerrordegeneralizacio´ncorrespondealvaloresperadodeladiferenciaentrelasp´erdidas
producidas por el algoritmo en el ejemplo z , en un caso cuando el conjunto de entrenamiento es
i
S (del cual z forma parte) y otro en donde z es reemplazado por un ejemplo z′ sampleado de
i i i
acuerdo a D. Si el lado derecho de la igualdad anterior es grande quiere decir que el algoritmo
es sensible a cambios en el conjunto de entrenamiento. Diremos que un algoritmo es estable si
justamente lo anterior no ocurre, es decir, el lado derecho de la igualdad anterior es pequen˜o.
Definicio´n 3. Sea ε : N → R una funci´on mon´otona decreciente. Diremos que un algoritmo A es
estable con tasa ε si para toda distribuci´on D sobre Z y para todo m se tiene
E (cid:0) ℓ(A(Si,z ))−ℓ(A(S,z )) (cid:1) ≤ ε(m).
(S,z′)∼Dm+1 i i
i∼Um
4.1. Tikhonov estabiliza. En lo que viene probaremos que el algoritmo RLM es estable cuando
estamos en el caso lipschitz y suave; adema´s supondremos que la clase de hipo´tesis es Rd. Este
caso ya captura tareas de apendizaje como regresio´n lineal y regresio´n log´ıstica. Diremos que una
funcio´n f : Rd → R es λ-fuertemente convexa si para todo x,y ∈ Rd y para todo α ∈ [0,1] se tiene
λ
(2) f(αx+(1−α)y) ≤ αf(x)+(1−α)f(y)− α(1−α)∥x−y∥2.
2 2

Ejercicio 2. Derive un corolario similar para el caso de tareas de aprendizaje CSB.


---
*Total de ejercicios: 16*

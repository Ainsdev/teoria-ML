# Pauta 6

> **Archivo:** `Pauta_6.pdf`  
> **Carpeta:** `Ay6`

---

<!-- Página 1 -->
Pontificia Universidad Cato´lica de Chile, 2026-1
Profesor: V. Verdugo
Ayudantes: J. Cabello e I. Vergara
AYUDANT´IA 6
APRENDIZAJE CONVEXO
IMT2260 TEOR´IA DE APRENDIZAJE AUTOMA´TICO
Lema 1. Sea S un conjunto convexo abierto. Una funci´on f : S → R es convexa si y solo si para
todo w ∈ S existe un vector v tal que
(14.8) ∀u ∈ S, f(u) ≥ f(w)+⟨u−w,v⟩.
Definicio´n 1 (Subgradientes). Un vector v que satisface la Ecuaci´on 14.8 se denomina subgradi-
ente de f en w. El conjunto de subgradientes de f en w se llama conjunto diferencial y se denota
por ∂f(w).
Pregunta 1. Pruebe que si f es convexa y diferenciable en un punto w, entonces su conjunto
diferencial(lossubgradientesevaluadosenesepunto)esexactamenteigualalconjuntoquecontiene
u´nicamente a su gradiente, es decir, ∂f(w) = {∇f(w)}.
Soluci´on:
Por definicio´n, un vector v es un subgradiente de f en w si para todo u en el dominio se cumple
la desigualdad:
f(u) ≥ f(w)+⟨v,u−w⟩
Como f es diferenciable y convexa en w, sabemos por la condicio´n de primer orden que el
gradiente siempre satisface esta desigualdad, por lo que ∇f(w) ∈ ∂f(w).
Para demostrar que es el u´nico elemento, tomemos un vector arbitrario v ∈ ∂f(w). Definimos
un vector de direcci´on cualquiera d y un escalar α > 0. Evaluando la condici´on de subgradiente
en un nuevo punto u = w+αd obtenemos:
f(w+αd) ≥ f(w)+α⟨v,d⟩
f(w+αd)−f(w)
≥ ⟨v,d⟩
α
Tomando el l´ımite cuando α → 0, el lado izquierdo corresponde exactamente a la derivada
direccional de f en la direcci´on d, la cual equivale a ⟨∇f(w),d⟩ debido a la diferenciabilidad de f.
Entonces tenemos:
⟨∇f(w),d⟩ ≥ ⟨v,d⟩ =⇒ ⟨∇f(w)−v,d⟩ ≥ 0
Dado que esta u´ltima desigualdad debe cumplirse para cualquier vector de direcci´on d, podemos
tomar el caso donde d = −(∇f(w)−v). Al sustituir esto, obtenemos:
−∥∇f(w)−v∥2 ≥ 0

<!-- Página 2 -->
La norma de un vector al cuadrado nunca puede ser estrictamente negativa, lo cual significa que
la u´nica forma de que se cumpla la inecuacio´n es si ∥∇f(w) − v∥2 = 0, es decir, si v = ∇f(w).
Por lo tanto, el u´nico subgradiente posible es el gradiente.
Pregunta 2. Sean g ,...,g funciones convexas y diferenciables en un abierto convexo A y sea
1 n
G(x) = max g (x). Pruebe que para todo w ∈ A se cumple que ∇g (w) ∈ ∂G(w) para
j∈{1,...,n} j i
todo i activo en w, i.e, g (W) = G(w). A partir de ello, encuentre un subdiferencial de G(w) =
i
max{0,1−y⟨w,x⟩}.
Soluci´on:
Sea w ∈ A un punto cualquiera. Por definici´on, la funcio´n ma´ximo satisface G(u) ≥ g (u) para
j
todo u ∈ A y para cualquier´ındice j ∈ {1,...,n}.
Como cada g es convexa y diferenciable, su gradiente en w satisface la desigualdad fundamental
j
de convexidad:
g (u) ≥ g (w)+⟨∇g (w),u−w⟩
j j j
Considerando que j es un´ındice activo en w, se tiene que g (w) = G(w). Luego, obtenemos que
j
para j activo en w:
G(u) ≥ g (u) ≥ g (w)+⟨∇g (w),u−w⟩ = G(w)+⟨∇g (w),u−w⟩
j j j j
Por lo tanto, la desigualdad anterior implica que el vector ∇g (w) es un subgradiente v´alido
j
para G en w.
Para G(w) = max{g (w),g (w)} con g (w) = 0 y g (w) = 1−y⟨w,x⟩ basta con ver los casos y
1 2 1 2
que se activa en cada w.
Pregunta 3. Sea S = {(x ,y ),...,(x ,y )} un conjunto linealmente separable de pares en Rd ×
1 1 m m
{1,−1}, y asuma que w∗ es el vector en Rd de m´ınima norma entre todos aquellos que satisfacen
y wTx ≥ 1, para cada i ∈ {1,...,m}. Defina una funci´on f(w) = max (1−y wTx ). Realice
i i i∈{1,...,m} i i
lo siguiente:
(a). Demuestre que min f(w) = 0.
w:∥w∥≤∥w∗∥
Respuesta:
En primer lugar es claro ver que min f(w) ≤ 0, esto pues,
w:∥w∥≤∥w∗∥
min f(w) ≤ f(w∗)
w:∥w∥≤∥w∗∥
= max (1−y w∗Tx ) ≤ 0 pues y w∗Tx ≥ 1∀i ∈ {1,...,m}
i i i i
i∈{1,...,m}
Para ver que no se puede cumplir que min f(w) < 0 basta con trabajar por contradiccio´n.
w:∥w∥≤∥w∗∥
Supongamos que,
min f(w) = c < 0
w:∥w∥≤∥w∗∥

<!-- Página 3 -->
Luego, sea w′ tal que alcanza ese m´ınimo, i.e,
c = max 1−y w′tx < 0
i i
1≤i≤m
∴ 1 < y w′tx ∀i ∈ {1,...,m}
i i
Luego, sea δ = min y w′tx − 1 > 0 el margen de exceso m´ınimo. Entonces se cumple
1≤i≤m i i
necesariamente que y w′tx ≥ 1+δ ∀i ∈ {1,...,m}. A partir de ello, podemos definir el hiperplano
i i
wˆ = w′/(1 + δ), el cua´l cumple claramente con que, ∥wˆ∥ < ∥w∗∥ y y wˆT x ≥ 1, para cada
i i
i ∈ {1,...,m}, esto pues,
∥wˆ∥ = (cid:13) (cid:13) (cid:13) 1 w′ (cid:13) (cid:13) (cid:13) = 1 ∥w′∥ ∧ y wˆT x = y (cid:18) w′ (cid:19)t x
i i i i
(cid:13)1+δ (cid:13) 1+δ 1+δ
1 1
≤ ∥w∗∥ pues ∥w′∥ ≤ ∥w∗∥ ∧ = y w′tx
i i
1+δ 1+δ
1
< ∥w∗∥ pues δ > 0 ∧ ≥ (1+δ) = 1 por definici´on de δ
1+δ
Obteni´endo as´ı que el vector wˆ es de menor norma que w∗ y cumple con y wˆT x ≥ 1, para cada
i i
i ∈ {1,...,m}, sin embargo sabemos por enunciado que w∗ es el vector de menor norma que cumple
esto, llegando as´ı a una contradiccio´n. Por lo que es imposible que min f(w) < 0 lo que
w:∥w∥≤∥w∗∥
sumado a que min f(w) ≤ 0 nos deja necesariamente que min f(w) = 0.
w:∥w∥≤∥w∗∥ w:∥w∥≤∥w∗∥
(b). Demuestre que si f(w) < 1, entonces w separa linealmente a S.
Respuesta:
Supongamos que, f(w) < 1, luego,
max 1−y wtx < 1
i i
1≤i≤n
∴ 1−y wtx < 1 ∀i ∈ {1,...,n}
i i
i.e, 0 < y wtx ∀i ∈ {1,...,n}
i i
Por lo que w separa linealmente a S.
(c). Calcule un subgradiente de la funci´on f.
Respuesta:
Sabemos que, f(w) = max 1−y wtx = max f (w) con f (w) = 1−y wtx por lo que, el
1≤i≤n i i 1≤i≤n i i i i
subdiferencial de f corresponde a,
 
(cid:91)
∂f(w) = Conv ∂f
i
(w)
i∈I(w)
con I(w) los´ındices donde se alcanza el ma´ximo (este resultado es el caso general de lo probado
en la pregunta 2, queda como propuesto demostrarlo). Luego, un elemento del subdiferencial de
f en w corresponde a simplemente tomar un j ∈ I(w) y luego, −y x ∈ ∂f (w) por lo que por el
j j j
resultado anterior, −y x ∈ ∂f(w) calculando as´ı un subgradiente para la funci´on.
j j

<!-- Página 4 -->
Pregunta 4. Propuesto: Sea X ⊆ {x ∈ Rn : ∥x∥ ≤ L}. Definamos
2
(cid:26) (cid:27)
(1) H := h(x) = sgn(⟨w,x⟩) : min|⟨w,x⟩| = 1,∥w∥ ≤ R .
2
x∈X
(1) Sean {x ,...,x } ⊆ X un conjunto que es aplastado por H. Pruebe que para todo y ∈
1 d
{−1,+1}d, existe w que satisface las condiciones en (1) tal que
(cid:42) (cid:43)
d
(cid:88)
d ≤ w, y x
i i
i=1
(2) Pruebe que dim (H) ≤ (LR)2.
VC
Solucio´n:
(1) Si el conjunto {x ,...,x } ⊆ X es aplastado por H, entonces para cualquier vector de
1 d
etiquetas y ∈ {−1,+1}d, existe un vector de pesos w que cumple las condiciones de (1) tal
que sgn(⟨w,x ⟩) = y para todo i = 1,...,d.
i i
Por la definicio´n de la clase de hipo´tesis en (1), sabemos que para todo x ∈ X se cumple
|⟨w,x⟩| ≥ min |⟨w,x′⟩| = 1. Dado que sgn(⟨w,x ⟩) = y , el producto y ⟨w,x ⟩ debe ser
x′∈X i i i i
positivo y, por lo tanto:
y ⟨w,x ⟩ = |⟨w,x ⟩| ≥ 1, ∀i = 1,...,d.
i i i
Sumandosobretodoslos´ındicesiyutilizandolalinealidaddelproductoescalar,obtenemos:
(cid:42) (cid:43)
d d d
(cid:88) (cid:88) (cid:88)
y ⟨w,x ⟩ = w, y x ≥ 1 = d.
i i i i
i=1 i=1 i=1
(cid:68) (cid:69)
Lo que demuestra la desigualdad solicitada: d ≤ w,
(cid:80)d
y x .
i=1 i i
(2) Partimos de la desigualdad obtenida en el punto anterior. Si el conjunto es aplastado, para
cualquier configuracio´n de signos y ∈ {−1,+1}d, existe un w con ∥w∥ ≤ R tal que:
2
(cid:42) (cid:43)
d
(cid:88)
d ≤ w, y x
i i
i=1
Aplicando la desigualdad de Cauchy-Schwarz y la restriccio´n sobre la norma de w:
(cid:13) (cid:13) (cid:13) (cid:13)
(cid:13)(cid:88) d (cid:13) (cid:13)(cid:88) d (cid:13)
d ≤ ∥w∥ (cid:13) y x (cid:13) ≤ R(cid:13) y x (cid:13)
2(cid:13) i i(cid:13) (cid:13) i i(cid:13)
(cid:13) (cid:13) (cid:13) (cid:13)
i=1 2 i=1 2
Elevando al cuadrado, obtenemos que para cada una de las 2d posibles combinaciones de
y, se cumple:
(cid:13) (cid:13)2
(cid:13)(cid:88) d (cid:13) (cid:88) d (cid:88) d
d2 ≤ R2(cid:13) y x (cid:13) = R2 y y ⟨x ,x ⟩
(cid:13) i i(cid:13) i j i j
(cid:13) (cid:13)
i=1 2 i=1 j=1

<!-- Página 5 -->
Dado que la desigualdad anterior es va´lida para todo y ∈ {−1,+1}d, tambi´en debe ser
va´lida para el promedio aritm´etico sobre todas las 2d combinaciones posibles:
(cid:32) (cid:33)
d d
1 (cid:88) (cid:88)(cid:88)
d2 ≤ R2 y y ⟨x ,x ⟩
2d i j i j
y∈{−1,+1}d i=1 j=1
Intercambiando el orden de las sumatorias:
 
d d
(cid:88)(cid:88) 1 (cid:88)
d2 ≤ R2 ⟨x i ,x j ⟩ 2d y i y j
i=1 j=1 y∈{−1,+1}d
Notamos que en el promedio interno:
• Si i = j, entonces y y = y2 = 1 para toda combinaci´on, por lo que el promedio es 1.
i j i
• Si i ̸= j, por simetr´ıa, la mitad de las combinaciones tiene y y = 1 y la otra mitad
i j
y y = −1, por lo que el promedio es 0.
i j
Por lo tanto, la sumatoria colapsa a:
d d
(cid:88) (cid:88)
d2 ≤ R2 ⟨x ,x ⟩ = R2 ∥x ∥2
i i i 2
i=1 i=1
Finalmente, usando que ∥x ∥ ≤ L para todo x ∈ X:
i 2
d2 ≤ R2(dL2) =⇒ d ≤ (LR)2
Como d representa el taman˜o de cualquier conjunto que puede ser aplastado por H, con-
cluimos que dim (H) ≤ (LR)2.
VC

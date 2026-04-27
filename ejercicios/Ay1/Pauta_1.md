# Pauta 1

> **Archivo:** `Pauta_1.pdf`  
> **Carpeta:** `Ay1`

---

<!-- Página 1 -->
Pontificia Universidad Cato´lica de Chile, 2026-1
Profesor: V. Verdugo
Ayudantes: J. Cabello e I. Vergara
AYUDANT´IA 1
INTRODUCCIO´N, ERM Y PROBABILIDADES
IMT2260 TEOR´IA DE APRENDIZAJE AUTOMA´TICO
Figure 1. Diagrama extraido de Learning From Data.
Pregunta 1. Escriba cada un1o de los siguientes casos en el framework de aprendizaje desde
datos, definiendo los siguientes elementos:
• Espacio de inputs X,
• Espacio de outputs Y,
• Funci´on objetivo f : X → Y,
• Especificaciones de la data que se va a trabajar.
(1) Reconocimiento de d´ıgitos escritos a mano.
(2) Determinacio´n de si un email es spam o no.
(3) Predicci´on del clima del siguiente d´ıa.
Solucio´n:
1. Reconocimiento de d´ıgitos escritos a mano.
• Espacio de inputs X: El conjunto de ima´genes de d´ıgitos (por ejemplo, una matriz de
p´ıxeles de 28×28, donde X ⊆ R784 o X ⊆ {0,...,255}784).

<!-- Página 2 -->
• Espacio de outputs Y: El conjunto de etiquetas discretas correspondientes a los d´ıgitos
decimales, Y = {0,1,2,3,4,5,6,7,8,9}.
• Funci´on objetivo f : X → Y: La funcio´n ideal que asigna a cada imagen de un d´ıgito
escrito a mano su valor num´erico real.
• Especificaciones de la data: Un conjunto de pares (x ,y ),...,(x ,y ), donde cada x
1 1 n n i
es una imagen procesada (escala de grises, centrada) y y es la etiqueta verificada por un
i
humano (ej. el dataset MNIST).
2. Determinacio´n de si un email es spam o no.
• Espacio de inputs X: Elconjuntodetodoslosposiblescorreoselectro´nicosrepresentados
como vectores de caracter´ısticas (frecuencia de palabras, presencia de enlaces, metadatos
del encabezado, etc.), X ⊆ Rd.
• Espacio de outputs Y: Un conjunto binario que representa las categor´ıas, Y = {+1,−1}
(donde +1 es spam y −1 no es spam).
• Funci´on objetivo f : X → Y: La regla verdadera pero desconocida que clasifica perfec-
tamente cualquier correo como spam o leg´ıtimo basado en su contenido y contexto.
• Especificaciones de la data: Una base de datos de correos electro´nicos histo´ricos eti-
quetados por usuarios o filtros de seguridad como ”spam” o ”inbox”.
3. Predicci´on del clima del siguiente d´ıa.
• Espacio de inputs X: Un vector multidimensional que contiene variables meteorolo´gicas
actuales e histo´ricas (temperatura, presio´n, humedad, velocidad del viento, etc.), X ⊆ Rd.
• Espacio de outputs Y: Dependiendo del enfoque, puede ser un valor continuo (ej. tem-
peratura en Y ⊆ R) o una categor´ıa (ej. Y = {soleado, nublado, lluvioso}).
• Funci´on objetivo f : X → Y: El sistema f´ısico/atmosf´erico complejo que determina el
estado del tiempo futuro dadas las condiciones presentes.
• Especificacionesdeladata: Seriestemporalesrecolectadasporestacionesmeteorolo´gicas
y sat´elites durante an˜os, registrando las condiciones diarias y el resultado observado al d´ıa
siguiente.
Pregunta 2. Sea H una clase de clasificadores binarios sobre un dominio X. Sea D una dis-
tribucio´n desconocida sobre X, y sea f ∈ H la hip´otesis objetivo (target). Fijamos una h ∈ H.
Demuestre que el valor esperado de L (h) sobre la elecci´on de la muestra S| es igual a L (h),
S x (D,f)
es decir:
E [L (h)] = L (h)
S|x∼Dm S (D,f)
Soluci´on:
El error de entrenamiento (o p´erdida emp´ırica) L (h) para una muestra S = (x ,...,x ) se
S 1 m
define como:
m
1 (cid:88)
L (h) = I
S
m
[h(xi)̸=f(xi)]
i=1

<!-- Página 3 -->
donde I es la funcio´n indicadora. El error real (o riesgo) se define como:
L (h) = P [h(x) ̸= f(x)] = E [I ]
(D,f) x∼D x∼D [h(x)̸=f(x)]
Luego, calculando la esperanza sobre la muestra S, donde cada x se extrae de forma indepen-
i
diente e id´enticamente distribuida (i.i.d.) de D:
(cid:34) (cid:35)
m
1 (cid:88)
E [L (h)] = E I
S∼Dm S S∼Dm
m
[h(xi)̸=f(xi)]
i=1
Luego, por la propiedad de linealidad, podemos sacar la constante 1/m y meter la esperanza
dentro de la sumatoria:
m
1 (cid:88)
= E [I ]
m
xi∼D [h(xi)̸=f(xi)]
i=1
Finalmente, como cada x sigue la misma distribucio´n D, cada t´ermino E[I ] es, por
i [h(xi)̸=f(xi)]
definicio´n, igual al error real L (h):
(D,f)
m
1 (cid:88) m
= L (h) = L (h) = L (h)
(D,f) (D,f) (D,f)
m m
i=1
Pregunta 3. Suponga que se cumple la llamada desigualdad de Hoeffding, i.e, Para una muestra
de taman˜o n, donde X es la proporcio´n observada y η es la proporcio´n real:
P(|X −η| ≥ ϵ) ≤ 2e−2ϵ2n
Luego, usando la desigualdad demuestre que para H = {h ,...,h } finita, S ∼ D una muestra y
1 m
D una distribuci´on, si h∗ ∈ H minimiza el error en la muestra, entonces,
P (|L (h∗)−L (h∗)| > ϵ) ≤ 2me−2ϵ2n
S D,f S
Solucio´n:
No podemos usar directamente la desigualdad de Hoeffding con X = L (h∗) y η = L (h∗)
S D,f
pues h∗ depende de la muestra y por lo tanto es una variable aleatoria
(cid:91)
P (|L (h∗)−L (h∗)| > ϵ) ≤ P ( |L (h)−L (h)| > ϵ)
S D,f S S D,f S
h∈H
(cid:88)
≤ P (|L (h)−L (h)| > ϵ) usando la cota de la unio´n
S D,f S
h∈H
(cid:88)
= 2e−2ϵ2n por la desigualdad de Hoeffding
h∈H
= 2me−2ϵ2n

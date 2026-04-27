# Ay 1 enunciado

> **Archivo:** `Ay_1_enunciado.pdf`  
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
Pregunta 2. Sea H una clase de clasificadores binarios sobre un dominio X. Sea D una dis-
tribucio´n desconocida sobre X, y sea f ∈ H la hip´otesis objetivo (target). Fijamos una h ∈ H.
Demuestre que el valor esperado de L (h) sobre la elecci´on de la muestra S| es igual a L (h),
S x (D,f)
es decir:
E [L (h)] = L (h)
S|x∼Dm S (D,f)

<!-- Página 2 -->
Pregunta 3. Suponga que se cumple la llamada desigualdad de Hoeffding, i.e, Para una muestra
de taman˜o n, donde X es la proporcio´n observada y η es la proporcio´n real:
P(|X −η| ≥ ϵ) ≤ 2e−2ϵ2n
Luego, usando la desigualdad demuestre que para H = {h ,...,h } finita, S ∼ D una muestra y
1 m
D una distribuci´on, si h∗ ∈ H minimiza el error en la muestra, entonces,
P (|L (h∗)−L (h∗)| > ϵ) ≤ 2me−2ϵ2n
S D,f S

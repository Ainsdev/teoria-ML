# Pauta 3

> **Archivo:** `Pauta_3.pdf`  
> **Carpeta:** `Ay3`

---

<!-- Página 1 -->
Pontificia Universidad Cato´lica de Chile, 2026-1
Profesor: V. Verdugo
Ayudantes: J. Cabello e I. Vergara
AYUDANT´IA 3
MODELOS LINEALES
IMT2260 TEOR´IA DE APRENDIZAJE AUTOMA´TICO
Pregunta 1. Sea H el conjunto de todas las esferas cerradas en Rn. Formalmente, H contiene
regiones de la forma {x ∈ Rn | ∥x−x ∥2 ≤ r} para x ∈ Rn y r ≥ 0. Demuestre que toda hip´otesis
0 0
de este modelo puede ser representada por un perceptron lineal.
Soluci´on:
Para representar una esfera como un modelo lineal, expandimos la condici´on de pertenencia
∥x−x ∥2 ≤ r:
0
f(x) = (r−∥x−x ∥2)
0
= (r−(∥x∥2 −2⟨x,x ⟩+∥x ∥2))
0 0
= (2x⊤x− ∥x∥2 +r−∥x ∥2)
0 0
(cid:124)(cid:123)(cid:122)(cid:125) (cid:124)(cid:123)(cid:122)(cid:125) (cid:124) (cid:123)(cid:122) (cid:125)
Lineal Cuadr´atico Constante
Definimos una transformaci´on de caracter´ısticas ϕ : Rn → Rn+1 que proyecta los puntos a un
espacio de mayor dimensi´on:
y˜= ϕ(x) = (x ,...,x ,∥x∥2)⊤ ∈ Rn+1
1 n
Bajo esta transformaci´on, el clasificador se convierte en una funcio´n lineal af´ın h (y˜) = ⟨w,y˜⟩+b
w
con los siguientes para´metros:
• Vector de pesos: w = (2x ,...,2x ,−1)⊤ ∈ Rn+1
0,1 0,n
• Bias (sesgo): b = r−∥x ∥2 ∈ R
0
Finalmente, an˜adiendo el t´ermino de sesgo al vector de pesos mediante w˜ = (b,w) y extendiendo
el vector de entrada como yˆ= (1,y˜), obtenemos la forma est´andar del hiperplano en Rn+2:
f(x) = sign(w˜⊤yˆ)
Pregunta 2. Demuestre que para cualquier entero positivo m, existe un vector w∗ ∈ Rd y una
secuencia de ejemplos {(x ,y ),...,(x ,y )} tales que:
1 1 m m
• R = max ∥x ∥ ≤ 1.
i i
• ∥w∗∥2 = m, y para todo i ≤ m, y ⟨w∗,x ⟩ ≥ 1 (lo que implica B2 ≤ m).
i i
• El Perceptro´n realiza exactamente m actualizaciones antes de converger.

<!-- Página 2 -->
Soluci´on:
Siguiendo la sugerencia, definimos el espacio de dimensio´n d = m y los ejemplos como la base
cano´nica con etiquetas positivas:
S = {(e ,1),(e ,1),...,(e ,1)}
1 2 m
(1) C´alculo de par´ametros:
• Como cada x = e , entonces ∥x ∥ = 1, luego R = 1.
i i i
• Sea w∗ = (1,1,...,1)⊤ ∈ Rm. Se cumple que y ⟨w∗,e ⟩ = 1 · 1 = 1, satisfaciendo la
i i
condicio´n de margen.
• La norma al cuadrado es ∥w∗∥2 = (cid:80)m 12 = m, por lo que B2 ≤ m.
j=1
(2) Ejecuci´on del Perceptr´on: Iniciamos con w(0) = 0. Para cada ejemplo (e ,1) en orden:
t
• En la iteracio´n t, el Perceptr´on evalu´a y ⟨w(t−1),e ⟩.
t t
• Como w(t−1) =
(cid:80)t−1
e , el producto punto ⟨w(t−1),e ⟩ = 0.
j=1 j t
• Al ser 0 ≤ 0, se cumple la condici´on de error y el algoritmo actualiza:
w(t) = w(t−1)+1·e
t
Este proceso se repite exactamente m veces (una por cada vector de la base).
Conclusi´on: El nu´mero de actualizaciones es T = m. La cota teo´rica establece que T ≤ R2B2.
Sustituyendo nuestros valores:
m ≤ (1)2 ·m = m
Como se alcanza la igualdad, la cota es ajustada.
PROPUESTO: Dado cualquier nu´mero m, encuentra un ejemplo de una secuencia de ejemplos
etiquetados ((x ,y ),...,(x ,y )) ∈ (R3 ×{−1,+1})m donde la cota de error (RB)2 sea exacta-
1 1 m m
mente igual a m y el algoritmo del perceptr´on est´e obligado a cometer m errores. Supo´n que los
datos son separables, donde B = min{∥w∥ : ∀i ∈ [m],y ⟨w,x ⟩ ≥ 1} y R = max ∥x ∥.
i i i i

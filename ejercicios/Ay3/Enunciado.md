# Enunciado

> **Archivo:** `Enunciado.pdf`  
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
Pregunta 2. Demuestre que para cualquier entero positivo m, existe un vector w∗ ∈ Rd y una
secuencia de ejemplos {(x ,y ),...,(x ,y )} tales que:
1 1 m m
• R = max ∥x ∥ ≤ 1.
i i
• ∥w∗∥2 = m, y para todo i ≤ m, y ⟨w∗,x ⟩ ≥ 1 (lo que implica B2 ≤ m).
i i
• El Perceptro´n realiza exactamente m actualizaciones antes de converger.
PROPUESTO: Dado cualquier nu´mero m, encuentra un ejemplo de una secuencia de ejemplos
etiquetados ((x ,y ),...,(x ,y )) ∈ (R3 ×{−1,+1})m donde la cota de error (RB)2 sea exacta-
1 1 m m
mente igual a m y el algoritmo del perceptr´on est´e obligado a cometer m errores. Supo´n que los
datos son separables, donde B = min{∥w∥ : ∀i ∈ [m],y ⟨w,x ⟩ ≥ 1} y R = max ∥x ∥.
i i i i

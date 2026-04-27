# Enunciado 6

> **Archivo:** `Enunciado_6.pdf`  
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
Pregunta 2. Sean g ,...,g funciones convexas y diferenciables en un abierto convexo A y sea
1 n
G(x) = max g (x). Pruebe que para todo w ∈ A se cumple que ∇g (w) ∈ ∂G(w) para
j∈{1,...,n} j i
todo i activo en w, i.e, g (W) = G(w). A partir de ello, encuentre un subdiferencial de G(w) =
i
max{0,1−y⟨w,x⟩}.
Pregunta 3. Sea S = {(x ,y ),...,(x ,y )} un conjunto linealmente separable de pares en Rd ×
1 1 m m
{1,−1}, y asuma que w∗ es el vector en Rd de m´ınima norma entre todos aquellos que satisfacen
y wTx ≥ 1, para cada i ∈ {1,...,m}. Defina una funci´on f(w) = max (1−y wTx ). Realice
i i i∈{1,...,m} i i
lo siguiente:
(a). Demuestre que min f(w) = 0.
w:∥w∥≤∥w∗∥
(b). Demuestre que si f(w) < 1, entonces w separa linealmente a S.
(c). Calcule un subgradiente de la funci´on f.
Pregunta 4. Propuesto: Sea X ⊆ {x ∈ Rn : ∥x∥ ≤ L}. Definamos
2
(cid:26) (cid:27)
(1) H := h(x) = sgn(⟨w,x⟩) : min|⟨w,x⟩| = 1,∥w∥ ≤ R .
2
x∈X
(1) Sean {x ,...,x } ⊆ X un conjunto que es fragmentado por H. Pruebe que para todo
1 d
y ∈ {−1,+1}n, existe w que satisface las condiciones en (1) tal que
(cid:42) (cid:43)
d
(cid:88)
d ≤ w, y x
i i
i=1

<!-- Página 2 -->
(2) Pruebe que dim (H) ≤ (LR)2.
VC

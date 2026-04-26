# -*- coding: utf-8 -*-
"""
Generador de apuntes IMT2260 - Teoria del Aprendizaje Automatico
"""
from fpdf import FPDF
import os

class ApuntesPDF(FPDF):
    def __init__(self):
        super().__init__(orientation='P', unit='mm', format='A4')
        self.set_auto_page_break(auto=True, margin=20)
        self.set_margins(20, 20, 20)
        self.add_page()

    def header(self):
        self.set_font('Helvetica', 'B', 8)
        self.set_text_color(100, 100, 100)
        self.cell(0, 6, 'IMT2260 - Teoria del Aprendizaje Automatico | Apuntes para Examen', align='C', new_x='LMARGIN', new_y='NEXT')
        self.set_draw_color(180, 180, 180)
        self.line(20, self.get_y(), 190, self.get_y())
        self.ln(2)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f'Pagina {self.page_no()}', align='C')

    def titulo_principal(self, texto):
        self.set_font('Helvetica', 'B', 20)
        self.set_text_color(30, 60, 120)
        self.cell(0, 12, texto, align='C', new_x='LMARGIN', new_y='NEXT')
        self.set_draw_color(30, 60, 120)
        self.set_line_width(0.8)
        self.line(20, self.get_y(), 190, self.get_y())
        self.set_line_width(0.2)
        self.ln(6)

    def titulo_seccion(self, numero, texto):
        self.ln(4)
        self.set_fill_color(30, 60, 120)
        self.set_text_color(255, 255, 255)
        self.set_font('Helvetica', 'B', 13)
        self.cell(0, 9, f'  {numero}. {texto}', fill=True, new_x='LMARGIN', new_y='NEXT')
        self.set_text_color(0, 0, 0)
        self.ln(3)

    def titulo_subseccion(self, texto):
        self.ln(2)
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(30, 80, 160)
        self.cell(0, 7, texto, new_x='LMARGIN', new_y='NEXT')
        self.set_text_color(0, 0, 0)
        self.ln(1)

    def titulo_sub2(self, texto):
        self.set_font('Helvetica', 'BI', 10)
        self.set_text_color(60, 60, 60)
        self.cell(0, 6, texto, new_x='LMARGIN', new_y='NEXT')
        self.set_text_color(0, 0, 0)

    def parrafo(self, texto):
        self.set_font('Helvetica', '', 9)
        self.set_text_color(30, 30, 30)
        self.multi_cell(self.epw, 5, texto)
        self.ln(1)

    def formula(self, texto):
        self.set_fill_color(240, 245, 255)
        self.set_font('Courier', '', 9)
        self.set_text_color(20, 40, 100)
        self.multi_cell(self.epw, 5, '  ' + texto, fill=True)
        self.set_text_color(0, 0, 0)
        self.ln(1)

    def definicion(self, titulo, texto):
        self.set_fill_color(248, 250, 230)
        self.set_draw_color(180, 200, 80)
        self.set_line_width(0.5)
        y_start = self.get_y()
        self.set_font('Helvetica', 'B', 9)
        self.set_text_color(80, 100, 0)
        self.multi_cell(self.epw, 5, f'DEF | {titulo}', fill=True)
        self.set_font('Helvetica', '', 9)
        self.set_text_color(30, 30, 30)
        self.multi_cell(self.epw, 5, texto, fill=True)
        self.set_line_width(0.2)
        self.set_draw_color(0, 0, 0)
        self.ln(1)

    def teorema(self, titulo, texto):
        self.set_fill_color(255, 245, 230)
        self.set_font('Helvetica', 'B', 9)
        self.set_text_color(160, 80, 0)
        self.multi_cell(self.epw, 5, f'TEOREMA | {titulo}', fill=True)
        self.set_font('Helvetica', '', 9)
        self.set_text_color(30, 30, 30)
        self.multi_cell(self.epw, 5, texto, fill=True)
        self.ln(1)

    def demostracion(self, texto):
        self.set_font('Helvetica', 'I', 8.5)
        self.set_text_color(60, 60, 60)
        self.set_fill_color(248, 248, 248)
        self.multi_cell(self.epw, 4.5, 'Demostracion: ' + texto, fill=True)
        self.set_text_color(0, 0, 0)
        self.ln(1)

    def pregunta_examen(self, numero, pregunta, respuesta=None):
        self.set_fill_color(255, 235, 235)
        self.set_font('Helvetica', 'B', 9)
        self.set_text_color(160, 0, 0)
        self.multi_cell(self.epw, 5, f'POSIBLE PREGUNTA {numero}:', fill=True)
        self.set_font('Helvetica', '', 9)
        self.set_text_color(30, 30, 30)
        self.multi_cell(self.epw, 5, pregunta, fill=True)
        if respuesta:
            self.set_fill_color(245, 245, 245)
            self.set_font('Helvetica', 'I', 8.5)
            self.set_text_color(50, 50, 50)
            self.multi_cell(self.epw, 4.5, 'Guia de respuesta: ' + respuesta, fill=True)
        self.set_text_color(0, 0, 0)
        self.ln(2)

    def bullet(self, texto, nivel=0):
        indent = nivel * 5
        self.set_font('Helvetica', '', 9)
        self.set_x(20 + indent)
        simbolo = '-' if nivel == 0 else '  *'
        self.multi_cell(170 - indent, 5, f'{simbolo} {texto}')

    def separador(self):
        self.ln(2)
        self.set_draw_color(200, 200, 200)
        self.line(20, self.get_y(), 190, self.get_y())
        self.ln(3)

    def alerta(self, texto):
        self.set_fill_color(255, 250, 220)
        self.set_font('Helvetica', 'B', 9)
        self.set_text_color(120, 80, 0)
        self.multi_cell(self.epw, 5, 'CLAVE: ' + texto, fill=True)
        self.set_text_color(0, 0, 0)
        self.ln(1)


def crear_indice(pdf):
    pdf.add_page()
    pdf.titulo_principal('INDICE GENERAL')

    secciones = [
        ('1', 'SEMANA 1 - Introduccion al Aprendizaje Automatico', 3),
        ('2', 'SEMANA 2 - ERM, Overfitting y Sesgo Inductivo', 5),
        ('3', 'SEMANA 3 - PAC Learning y Convergencia Uniforme', 7),
        ('4', 'SEMANA 4 - Semiespacios, Perceptron, Reg. Lineal y Logistica', 10),
        ('5', 'SEMANA 5 - Dimension VC y Teorema Fundamental', 13),
        ('6', 'SEMANA 6 - Aprendizaje Convexo (Funciones, Lipschitz, Suaves)', 16),
        ('7', 'SEMANA 7 - RLM, Estabilidad y Garantias CLB/CSB', 19),
        ('8', 'FORMULARIO RAPIDO - Todas las Formulas Clave', 22),
        ('9', 'PREGUNTAS TIPO EXAMEN CON SOLUCIONES', 24),
        ('10', 'EJERCICIOS DE AUXILIARES (Enunciados y Soluciones)', 27),
    ]

    pdf.set_font('Helvetica', '', 11)
    for num, titulo, pag in secciones:
        pdf.set_text_color(30, 60, 120)
        pdf.set_font('Helvetica', 'B', 11)
        pdf.cell(10, 8, num + '.')
        pdf.set_font('Helvetica', '', 11)
        pdf.set_text_color(30, 30, 30)
        pdf.cell(145, 8, titulo)
        pdf.set_text_color(100, 100, 100)
        pdf.cell(15, 8, f'Pag. {pag}', align='R', new_x='LMARGIN', new_y='NEXT')

    pdf.ln(4)
    pdf.set_fill_color(255, 250, 220)
    pdf.set_font('Helvetica', 'B', 10)
    pdf.set_text_color(120, 80, 0)
    pdf.multi_cell(pdf.epw, 6, 'INSTRUCCION: Este documento esta disenado para ser llevado al examen. Usa el indice para navegar rapidamente. Las secciones de "Posibles Preguntas" estan marcadas en rojo. Las formulas clave en azul.', fill=True)
    pdf.set_text_color(0, 0, 0)


def semana1(pdf):
    pdf.add_page()
    pdf.titulo_seccion('1', 'SEMANA 1: Introduccion al Aprendizaje Automatico')

    pdf.titulo_subseccion('1.1 Tipos de Aprendizaje')
    pdf.bullet('Supervisado vs No supervisado: Supervisado = datos etiquetados disponibles. No supervisado = sin etiquetas, detectar patrones.')
    pdf.bullet('Activo vs Pasivo: Pasivo = observa el ambiente sin interactuar. Activo = realiza consultas para obtener etiquetas.')
    pdf.bullet('Estadistico: La naturaleza actua como maestro pasivo a traves de un proceso estocastico. Puede ser adversarial.')
    pdf.bullet('Online vs Batch: Online = respuesta en tiempo real. Batch = datos disponibles antes de resolver la tarea.')

    pdf.titulo_subseccion('1.2 Modelo Formal de Aprendizaje')
    pdf.definicion('Dominio (X)', 'Conjunto de objetos a etiquetar. Cada x in X es un vector de caracteristicas (instancia del problema). Ejemplo: cerezas con atributos color y textura.')
    pdf.definicion('Etiquetas (Y)', 'Conjunto de posibles etiquetas. Ejemplo binario: Y = {0, 1} donde 1 = buen sabor, 0 = mal sabor.')
    pdf.definicion('Conjunto de Entrenamiento (S)', 'S C= X x Y, conjunto de ejemplos etiquetados. Cada s in S es un "ejemplo". Generado i.i.d. segun distribucion D y etiquetado segun f.')
    pdf.definicion('Predictor / Hipotesis (h)', 'Output del learner: h: X -> Y. Tambien llamado clasificador. Objetivo: aprender la funcion f.')
    pdf.definicion('Distribucion D y Funcion f', 'D = distribucion de probabilidad desconocida sobre X (o X x Y). f: X -> Y = funcion de etiquetado correcta (desconocida). El learner solo ve S.')

    pdf.titulo_subseccion('1.3 Metrica de Error')
    pdf.teorema('Error de Generalizacion (Riesgo Real)', 'El error de generalizacion del predictor h se define como:\n  L_{D,f}(h) = D({x in X : h(x) != f(x)})\nEs la medida de probabilidad de clasificar incorrectamente. Tambien llamado "riesgo" o "error real".\nNOTA: D y f son DESCONOCIDAS para el learner. Solo se puede medir L_S(h).')

    pdf.pregunta_examen('1.1',
        'Define formalmente los componentes de una tarea de aprendizaje estadistico. ¿Por que el learner no puede minimizar directamente el error de generalizacion?',
        'Dominio X, etiquetas Y, S de entrenamiento, predictor h: X->Y, distribucion D (desconocida), f correcta (desconocida). El learner no puede minimizar L_{D,f} porque D y f son desconocidas; solo tiene acceso a S.')

    pdf.pregunta_examen('1.2',
        'Explica la diferencia entre aprendizaje supervisado y no supervisado con un ejemplo.',
        'Supervisado: se tiene S con etiquetas (spam/no spam con historico etiquetado). No supervisado: sin etiquetas, detectar anomalias o patrones. Diferencia clave: presencia/ausencia de etiquetas en datos de entrenamiento.')


def semana2(pdf):
    pdf.add_page()
    pdf.titulo_seccion('2', 'SEMANA 2: ERM, Overfitting y Sesgo Inductivo')

    pdf.titulo_subseccion('2.1 Error Empirico y ERM')
    pdf.definicion('Error Empirico (Riesgo Empirico)', 'Dado S = {(x1,y1),...,(xm,ym)}, el error empirico es:\n  L_S(h) = (1/m) * |{i in [m] : h(xi) != yi}|\nFraccion de veces que h se equivoca en S. El algoritmo ERM minimiza L_S(h).')
    pdf.formula('ERM_H = argmin_{h in H} L_S(h)')

    pdf.titulo_subseccion('2.2 Overfitting')
    pdf.parrafo('El ERM sin restriccion puede llevar a overfitting: L_S(h) = 0 pero L_{D,f}(h) = 1/2.')
    pdf.parrafo('Ejemplo clasico: X = B(0,1), f(x) = 1 si x in B(0,1/sqrt(2)). Predictor que memoriza S tiene error empirico 0 pero error real = 1/2 (ratio de areas de bolas).')
    pdf.alerta('Overfitting: error empirico bajo pero error de generalizacion alto. ERM puede colapsar si no se restringe H.')

    pdf.titulo_subseccion('2.3 Sesgo Inductivo')
    pdf.definicion('Sesgo Inductivo', 'Restriccion del espacio de busqueda a una clase de hipotesis H. El learner queda sesgado a escoger en H:\n  min_{h in H} L_S(h)\nMas restriccion H => menos overfitting pero mayor sesgo.')
    pdf.parrafo('Trade-off fundamental: H muy pequena = alto sesgo; H muy grande = alto riesgo de overfitting.')

    pdf.titulo_subseccion('2.4 ERM en Clases Finitas: Garantias de Aprendizaje')
    pdf.definicion('Supuesto de Realizacion', 'Existe h* in H tal que L_{D,f}(h*) = 0. Es decir, la clase H contiene un predictor perfecto.')
    pdf.definicion('Confianza (1-delta)', 'Probabilidad de samplear S tal que el predictor resultante tenga error bajo. delta in (0,1) cercano a 0.')
    pdf.definicion('Precision (epsilon)', 'Cota superior para el error de generalizacion. Exito si L_{D,f}(h_S) <= epsilon.')

    pdf.teorema('Teorema de Garantias (Clases Finitas, Supuesto de Realizacion)',
        'Sea H finita, epsilon,delta in (0,1). Si m >= (1/epsilon)*ln(|H|/delta), entonces bajo supuesto de realizacion:\n  L_{D,f}(h_S) <= epsilon con probabilidad >= 1-delta\ndonde h_S es el predictor ERM y (x1,...,xm) ~ D^m.')

    pdf.formula('m >= (1/epsilon) * ln(|H|/delta)  =>  L_{D,f}(h_S) <= epsilon  con prob >= 1-delta')

    pdf.demostracion('Sea H_B = {h in H : L_{D,f}(h) > epsilon} (hipotesis malas) y M = {S_X : existe h in H_B con L_S(h)=0}.\n1. Por realizacion: h_S tiene L_S(h_S)=0, luego si L_{D,f}(h_S)>epsilon => h_S in H_B => S in M.\n2. Cota de la union: D^m({S: L>epsilon}) <= D^m(M) <= sum_{h in H_B} D^m({S: L_S(h)=0})\n3. Para h fijo con L_{D,f}(h)>epsilon: D^m({L_S(h)=0}) = prod D(f(xi)=h(xi)) = (1-L_{D,f}(h))^m <= (1-epsilon)^m <= e^{-epsilon*m}\n4. Luego: D^m({L>epsilon}) <= |H|*e^{-epsilon*m} <= delta si m >= (1/epsilon)*ln(|H|/delta). QED.')

    pdf.pregunta_examen('2.1',
        'Enuncia y demuestra el Teorema de garantias de ERM para clases finitas bajo el supuesto de realizacion.',
        'Enunciar: m >= (1/eps)*ln(|H|/delta) => L_{D,f}(h_S)<=eps con prob 1-delta. Demostracion: definir H_B y M, usar cota de union, calcular probabilidad de error empirico cero para h in H_B usando independencia i.i.d., aplicar (1-x)<=e^{-x}.')

    pdf.pregunta_examen('2.2',
        '¿Que es el overfitting? Da un ejemplo concreto y explica por que ERM puede llevarlo a producir.',
        'Overfitting: L_S(h)=0 pero L_{D,f}(h) alto. Ejemplo: predictor que memoriza puntos de S, L_S=0 pero error real=1/2 (el conjunto S es finito mientras la region positiva tiene area positiva). ERM sin restriccion H busca minimizar L_S sin garantia de generalizacion.')


def semana3(pdf):
    pdf.add_page()
    pdf.titulo_seccion('3', 'SEMANA 3: PAC Learning y Convergencia Uniforme')

    pdf.titulo_subseccion('3.1 PAC Learning (Supuesto de Realizacion)')
    pdf.definicion('PAC Learnable (version realizable)',
        'H es PAC learnable si existen m_H:(0,1)^2->N y algoritmo A tal que:\n  Para todo eps,delta in (0,1), D, f (con realizacion), al ejecutar A con m >= m_H(eps,delta) muestras i.i.d.:\n  A retorna h con L_{D,f}(h) <= eps con probabilidad >= 1-delta.\nm_H es la "sample complexity" (complejidad muestral).')

    pdf.formula('Corolario: Toda clase finita H es PAC learnable con m_H(eps,delta) <= (1/eps)*log(|H|/delta)')

    pdf.titulo_subseccion('3.2 PAC Learning Agnostico')
    pdf.parrafo('El supuesto de realizacion es fuerte. El enfoque agnostico NO asume que existe h* perfecta en H.')
    pdf.definicion('Error de Generalizacion Agnostico',
        'L_D(h) = D(h(x) != y)\nDistribucion conjunta D sobre X x Y. No se referencia a f.')
    pdf.definicion('PAC Learnable Agnostico',
        'H es PAC learnable agnostico si existen m_H y A tal que:\n  Para todo eps,delta, D sobre X x Y, m >= m_H(eps,delta):\n  A retorna h con L_D(h) <= min_{g in H} L_D(g) + eps  con prob >= 1-delta.\nBuscamos ser tan buenos como el mejor en H (aproximacion epsilon-aditiva).')
    pdf.formula('L_D(h) <= min_{g in H} L_D(g) + eps  con prob >= 1-delta')

    pdf.titulo_subseccion('3.3 Funciones de Perdida Generales')
    pdf.definicion('Funcion de Perdida',
        'l: H x X x Y -> R es funcion de perdida si l(h,x,y) >= 0 para todo h, x, y.\nZ = X x Y (dominio de datos).')
    pdf.bullet('Perdida 0-1: l(h,x,y) = 1 si h(x)!=y, 0 si no. L_D(h) = D(h(x)!=y).')
    pdf.bullet('Perdida cuadratica: l(h,x,y) = (h(x)-y)^2. Para regresion.')
    pdf.formula('Riesgo real:     L_D(h) = E_D[l(h,z)]')
    pdf.formula('Riesgo empirico: L_S(h) = (1/m) * sum_{i=1}^m l(h,zi)')

    pdf.titulo_subseccion('3.4 Convergencia Uniforme y Representatividad')
    pdf.definicion('Conjunto epsilon-representativo',
        'S C= Z es epsilon-representativo (para H, l, D) si para todo h in H:\n  |L_S(h) - L_D(h)| <= epsilon')
    pdf.definicion('Convergencia Uniforme',
        'H satisface convergencia uniforme si existe C_H:(0,1)^2->N tal que:\n  Para todo eps,delta, D: muestra i.i.d. de tamano >= C_H(eps,delta) es eps-representativa con prob >= 1-delta.')
    pdf.teorema('Lema de Representatividad',
        'Si S es eps/2-representativo y h in ERM_H, entonces:\n  L_D(h) <= min_{g in H} L_D(g) + eps\nDemostracion: L_D(h) <= L_S(h)+eps/2 <= L_S(g)+eps/2 <= L_D(g)+eps/2+eps/2 = L_D(g)+eps.')

    pdf.titulo_subseccion('3.5 Desigualdad de Hoeffding')
    pdf.teorema('Desigualdad de Hoeffding',
        'Sean theta_1,...,theta_m i.i.d. con soporte en [a,b] y E[theta_i]=mu. Entonces:\n  P(|mu - (1/m)*sum theta_i| > eps) <= 2*exp(-2*m*eps^2/(b-a)^2)\nPara l <= 1 (b-a=1): P(|L_D(h)-L_S(h)| > eps) <= 2*exp(-2*m*eps^2)')
    pdf.formula('P(|mu - (1/m)*sum_i theta_i| > eps) <= 2*exp(-2*m*eps^2/(b-a)^2)')

    pdf.titulo_subseccion('3.6 Clases Finitas son PAC Learnables (Agnostico)')
    pdf.teorema('Theorem: PAC Agnostico para Clases Finitas',
        'Sea H finita, l <= 1. Entonces H es PAC learnable agnostico con:\n  m_H(eps,delta) <= (2/eps^2) * log(2|H|/delta)\nDemostracion: Se usa Hoeffding + cota de union + Lema de Representatividad.')
    pdf.formula('m_H(eps,delta) <= (2/eps^2) * log(2|H|/delta)')
    pdf.demostracion('1. Convergencia uniforme C_H: para h fijo, Hoeffding da P(|L_D(h)-L_S(h)|>eps) <= 2*exp(-2m*eps^2).\n2. Union bound sobre H: P(existe h: |L_D-L_S|>eps) <= 2|H|*exp(-2m*eps^2).\n3. Igualar a delta: 2|H|*exp(-2m*eps^2)<=delta => m >= log(2|H|/delta)/(2eps^2).\n4. Por lema representatividad con eps/2: m_H <= C_H(eps/2,delta) <= 2*log(2|H|/delta)/eps^2.')

    pdf.pregunta_examen('3.1',
        'Define PAC learning agnostico y compara con la version con supuesto de realizacion.',
        'Realizacion: existe h* in H perfecta, garantia L_{D,f}(h_S)<=eps. Agnostico: sin suponer h* perfecta, garantia L_D(h) <= min_{g in H} L_D(g) + eps. Agnostico es mas robusto. Sample complexity agnostica ~1/eps^2 vs realizable ~1/eps.')

    pdf.pregunta_examen('3.2',
        'Enuncia y demuestra el Lema de Representatividad.',
        'Si S es eps/2-representativo, entonces ERM h_S cumple L_D(h_S) <= min_{g in H} L_D(g) + eps.\nDem: h_S minimiza L_S => L_S(h_S)<=L_S(g). Por representatividad: L_D(h_S)<=L_S(h_S)+eps/2<=L_S(g)+eps/2<=L_D(g)+eps.')

    pdf.pregunta_examen('3.3',
        '¿Por que la convergencia uniforme es "suficiente" para aprender? ¿Es tambien necesaria?',
        'Suficiente: si S es eps/2-representativo con alta prob, ERM garantiza buen predictor (lema). Para clasificacion binaria con perdida 0-1: convergencia uniforme <=> PAC learnable <=> VC dim finita (Teorema Fundamental, Semana 5).')


def semana4(pdf):
    pdf.add_page()
    pdf.titulo_seccion('4', 'SEMANA 4: Semiespacios, Perceptron, Regresion Lineal y Logistica')

    pdf.titulo_subseccion('4.1 Clase de Semiespacios (Predictores Lineales)')
    pdf.definicion('Predictor Lineal Afin',
        'Dado w in R^{d+1}: h_w(x) = sum_{j=1}^d w_j*x_j + w_{d+1} = <w, (x,1)>\nDominio X=R^d, Etiquetas Y={1,-1}.')
    pdf.definicion('Clase de Semiespacios H_d',
        'H_d = {sign(h_w) : w in R^{d+1}}\ndonde sign(a) = 1 si a>=0, -1 si a<0.\nCada predictor divide R^d en dos semiespacios (hiperplano separador).')
    pdf.alerta('Supuesto de realizacion = "caso separable": existe hiperplano que separa perfectamente etiquetas +1 y -1.')

    pdf.titulo_subseccion('4.2 Predictor ERM via Programacion Lineal')
    pdf.parrafo('En el caso separable, el predictor ERM tiene L_S(h)=0, es decir, clasifica correctamente todos los ejemplos.')
    pdf.formula('Condicion: sign(h_w(xi)) = yi para todo i\n<=> yi * <w, (xi,1)> > 0 para todo i\n<=> yi * <W, (xi,1)> >= 1 (normalizando W=w/lambda, lambda=min y_i<w,(xi,1)>)')
    pdf.parrafo('La ultima condicion es lineal en W => se puede resolver como Programacion Lineal (factibilidad).')

    pdf.titulo_subseccion('4.3 Algoritmo Perceptron (Rosenblatt, 1958)')
    pdf.parrafo('Alternativa iterativa al PL para encontrar predictor ERM en caso separable.')
    pdf.formula('ALGORITMO PERCEPTRON:\n  Inicializar w = w^(0) = 0, T = 0\n  Mientras exista (x,y) in S con y*<w,(x,1)> <= 0:\n    t = t+1\n    w^(t) = w^(t-1) + y*(x,1)\n    w = w^(t)\n  Retornar w^(T)')

    pdf.definicion('Parametros del Perceptron',
        'B_S = min{||w||_2 : y_i*<w,(xi,1)> >= 1 para todo i}  (norma minima del separador normalizado)\nR_S = max_i ||(xi,1)||_2  (tamano maximo de un ejemplo)')

    pdf.teorema('Teorema de Convergencia del Perceptron',
        'En el caso separable, el Perceptron retorna un predictor ERM.\nNumero de iteraciones T <= R_S^2 * B_S^2.')
    pdf.formula('T <= R_S^2 * B_S^2')
    pdf.demostracion('Probar: <w*,w^(T)> / (||w*|| * ||w^(T)||) >= sqrt(T)/(B_S*R_S).\nPor Cauchy-Schwarz, LHS <= 1, entonces sqrt(T) <= B_S*R_S, luego T <= R_S^2*B_S^2.\n\nCota inferior del numerador: en cada iter t con ejemplo (x_it, y_it):\n  <w*,w^(t)> - <w*,w^(t-1)> = y_it*<w*,(x_it,1)> >= 1 (por definicion de B_S)\n  => <w*,w^(T)> >= T  (telescopico, usando w^(0)=0)\n\nCota superior del denominador: en cada iter t (ejemplo mal clasificado):\n  ||w^(t)||^2 = ||w^(t-1) + y_it*(x_it,1)||^2 = ||w^(t-1)||^2 + 2y_it*<w^(t-1),(x_it,1)> + ||(x_it,1)||^2\n  Como el ejemplo esta mal clasificado: 2y_it*<w^(t-1),(x_it,1)> <= 0\n  => ||w^(t)||^2 <= ||w^(t-1)||^2 + R_S^2\n  => ||w^(T)||^2 <= T*R_S^2\n\nCombinando: <w*,w^(T)>/(||w*||*||w^(T)||) >= T/(B_S*sqrt(T*R_S^2)) = sqrt(T)/(B_S*R_S). QED.')

    pdf.titulo_subseccion('4.4 Regresion Lineal')
    pdf.definicion('Regresion Lineal',
        'X=R^d, Y=R. Clase H_rl = {h_{w,b}: w in R^d, b in R} con h_{w,b}(x) = <w,x>+b.\nFuncion de perdida: l(h_{w,b},x,y) = (h_{w,b}(x)-y)^2 (error cuadratico).\nERM: minimizar MSE sobre S.')
    pdf.formula('min_{w in R^{d+1}} (1/m)*sum_i (<w,(xi,1)> - yi)^2')
    pdf.parrafo('Problema convexo e irrestricto. Condicion de primer orden: Aw = q donde:')
    pdf.formula('A = sum_i (xi,1)*(xi,1)^T    q = sum_i yi*(xi,1)')
    pdf.formula('Solucion: w = A^{-1}*q  (si A invertible)\n          w = A^+ * q  (inversa de Moore-Penrose si A singular)')

    pdf.titulo_subseccion('4.5 Regresion Logistica')
    pdf.definicion('Regresion Logistica',
        'X=R^d, Y=[0,1] (probabilidades). Relaja clasificacion binaria.\nClase: H_log = {phi_sig(h_w): w in R^{d+1}}\nFuncion sigmoide: phi_sig(alpha) = 1/(1+e^{-alpha})\nInterpretacion: P(etiqueta=1 | x) = phi_sig(<w,(x,1)>)')
    pdf.formula('phi_sig(alpha) = 1/(1+e^{-alpha})')
    pdf.bullet('<w,(x,1)> >> 0  =>  phi_sig ~ 1  (prediccion clara)')
    pdf.bullet('<w,(x,1)> ~ 0   =>  phi_sig ~ 1/2 (incertidumbre)')
    pdf.bullet('<w,(x,1)> << 0  =>  phi_sig ~ 0  (prediccion clara negativa)')
    pdf.definicion('Funcion de Perdida Logistica',
        'l(h_w, z, y) = log(1 + exp(-y*<w,z>))\nNota: este valor ~ 0 cuando y*<w,z> es grande (prediccion correcta y segura).')
    pdf.formula('ERM logistico: min_{w in R^{d+1}} sum_i log(1 + exp(-yi*<w,(xi,1)>))')

    pdf.pregunta_examen('4.1',
        'Enuncia y demuestra el teorema de convergencia del Perceptron.',
        'Teorema: Perceptron termina en T <= R_S^2 * B_S^2 iteraciones y retorna ERM. Demostracion: acota <w*,w^T>/(||w*||*||w^T||) >= sqrt(T)/(B_S*R_S). Usar Cauchy-Schwarz para concluir T <= R_S^2*B_S^2. Cota inferior del numerador: <w*,w^T> >= T. Cota superior denominador: ||w^T||^2 <= T*R_S^2.')

    pdf.pregunta_examen('4.2',
        '¿Como se encuentra el predictor ERM en regresion lineal? ¿Que sucede cuando A es singular?',
        'Condicion KKT (primer orden): Aw = q. Si A invertible: w = A^{-1}q. Si singular: se usa inversa de Moore-Penrose A^+ = VD^+V^T (descomposicion espectral A=VDV^T, D^+_{ii}=1/D_{ii} si D_{ii}>0, 0 si no).')

    pdf.pregunta_examen('4.3',
        '¿Que es la funcion sigmoide y por que se usa en regresion logistica?',
        'phi_sig(alpha)=1/(1+e^{-alpha}), mapea R -> [0,1]. Permite interpretar la salida como probabilidad P(y=1|x). Cuando <w,x>~0 hay incertidumbre (phi~0.5). La perdida logistica log(1+exp(-y<w,x>)) es convexa en w.')


def semana5(pdf):
    pdf.add_page()
    pdf.titulo_seccion('5', 'SEMANA 5: Dimension VC y Teorema Fundamental')

    pdf.titulo_subseccion('5.1 Restriccion y Aplastamiento')
    pdf.definicion('Restriccion de H sobre C',
        'Dado C = {c1,...,cm} C= X finito, la restriccion h_C: C->{0,1} cumple h_C(c)=h(c) para todo c in C.\nH_C = {h_C : h in H}: conjunto de restricciones de la clase.')
    pdf.definicion('Aplastar un Conjunto',
        'H APLASTA a C si H_C = {0,1}^C, es decir, H puede generar TODAS las 2^|C| posibles funciones sobre C.')
    pdf.alerta('Si H aplasta conjuntos grandes, un adversario puede elegir cualquier etiquetado => el aprendizaje se vuelve imposible.')

    pdf.titulo_subseccion('5.2 Dimension de Vapnik-Chervonenkis (VC)')
    pdf.definicion('Dimension VC',
        'VCdim(H) = tamano del subconjunto finito mas grande de X que puede ser aplastado por H.\nSi H aplasta conjuntos arbitrariamente grandes: VCdim(H) = infinito.')
    pdf.parrafo('Para probar VCdim(H) = d:')
    pdf.bullet('(a) Existe conjunto de tamano d aplastado por H.', 0)
    pdf.bullet('(b) Ningun conjunto de tamano d+1 es aplastado por H.', 0)

    pdf.titulo_sub2('Ejemplos de Calculo de VC dim:')
    pdf.formula('Umbrales en R: H={Ha:a in R}, Ha(x)=1 si x<a   =>   VCdim=1\n  (aplasta {c}, NO aplasta {c1<=c2}: no puede lograr g(c1)=0, g(c2)=1 pues umbral es no-creciente)')
    pdf.formula('Intervalos en R: H={h_{a,b}:a<=b}, h_{a,b}(x)=1 si x in (a,b)  =>  VCdim=2\n  (aplasta {9,10}; NO aplasta {c1<=c2<=c3}: imposible obtener (1,0,1))')
    pdf.formula('Clases Finitas: VCdim(H) <= log_2(|H|)\n  (para aplastar C: 2^|C| <= |H| => |C| <= log2|H|)')
    pdf.formula('Clasificadores Lineales en R^d: VCdim(H)=d+1\n  H = {sign(<w,x>+b): w in R^d, b in R}')

    pdf.demostracion('VCdim de clasificadores lineales = d+1:\nAplastar d+1 puntos: x0=0, xi=ei (base canonica). Para etiquetado y0,...,yd in {-1,1}:\n  Define b=y0/2 (sign(b)=y0, clasifica x0 correctamente)\n  Define wi=yi-b para i=1,...,d\n  Entonces <w,ei>+b = wi+b = yi. Asi sign(<w,xi>+b)=yi. QED parte (a).\nEjercicio: ningún conjunto de d+2 puntos es aplastado (ver apuntes).')

    pdf.titulo_subseccion('5.3 Funcion de Crecimiento y Lema de Sauer-Shelah-Perles')
    pdf.definicion('Funcion de Crecimiento tau_H',
        'tau_H(m) = max_{CC=X:|C|=m} |H_C|\nMaximo numero de funciones obtenibles restringiendo H a conjuntos de tamano m.\nSi m <= VCdim(H): tau_H(m) = 2^m (exponencial)')
    pdf.teorema('Lema de Sauer-Shelah-Perles',
        'Si VCdim(H) = d finito, entonces para todo m >= d+1:\n  tau_H(m) <= sum_{i=0}^d C(m,i) <= (e*m/d)^d\nCrecimiento POLINOMIAL O(m^d) para m > d.')
    pdf.formula('tau_H(m) <= (e*m/d)^d  para m >= d+1  (d = VCdim(H))')

    pdf.titulo_subseccion('5.4 Teorema Fundamental del Aprendizaje Estadistico')
    pdf.teorema('Teorema Fundamental (Clasificacion Binaria, Perdida 0-1)',
        'Para H con funciones de X a {0,1}, las siguientes son EQUIVALENTES:\n  (1) H satisface la propiedad de convergencia uniforme.\n  (2) H es PAC learnable (agnostico).\n  (3) VCdim(H) es finita.\nEsto caracteriza completamente las clases aprendibles en clasificacion binaria.')
    pdf.alerta('CLAVE: VCdim finita <=> PAC learnable <=> convergencia uniforme (para clasificacion 0-1)')

    pdf.parrafo('Para la demostracion se necesita el Lema 2:')
    pdf.formula('Lema 2: |L_S(h)-L_D(h)| <= (4 + sqrt(log(tau_H(2m)))) / (delta*sqrt(2m))  con prob >= 1-delta')
    pdf.parrafo('Combinando Lema 2 y Lema 1 (Sauer), la complejidad muestral esta acotada por:')
    pdf.formula('m >= max{d, (d/2)*e^{16/d-1}, (8d/(delta^2*eps^2))*log(4d/(delta^2*eps^2)) + 4d*log(2e/d)/(delta^2*eps^2)}')

    pdf.pregunta_examen('5.1',
        'Enuncia el Teorema Fundamental del Aprendizaje Estadistico. ¿Que implica para clases con VCdim infinita?',
        'Equivalencia de (1),(2),(3). Clases con VCdim infinita NO son PAC learnables en clasificacion binaria: no existe cantidad finita de muestras que garantice error arbitrariamente pequeno con confianza alta.')

    pdf.pregunta_examen('5.2',
        'Calcula VCdim de la clase de intervalos en R y justifica por que no se puede aplastar un conjunto de 3 elementos.',
        'VCdim=2. Aplasta {9,10}: g1=(0,1) via h_{9.5,11}, g2=(1,0) via h_{7,9.5}, g3=(0,0) via h fuera, g4=(1,1) via h grande.\nNo aplasta 3 elementos c1<=c2<=c3: imposible obtener (1,0,1) porque si intervalo cubre c1 y c3 debe cubrir c2 (convexidad del intervalo).')

    pdf.pregunta_examen('5.3',
        'Enuncia el Lema de Sauer-Shelah-Perles y explica su importancia para PAC learning.',
        'tau_H(m) <= (em/d)^d para m>=d+1. Importancia: convierte el crecimiento exponencial en polinomial, lo que permite controlar la convergencia uniforme. Sin este lema, la funcion de crecimiento podria ser 2^m para siempre, haciendo imposible el aprendizaje.')


def semana6(pdf):
    pdf.add_page()
    pdf.titulo_seccion('6', 'SEMANA 6: Aprendizaje Convexo')

    pdf.titulo_subseccion('6.1 Funciones Convexas')
    pdf.definicion('Funcion Convexa',
        'f:R^d->R es convexa si para todo x,y in R^d y lambda in [0,1]:\n  f(lambda*x + (1-lambda)*y) <= lambda*f(x) + (1-lambda)*f(y)')
    pdf.parrafo('Si f es diferenciable, la convexidad es equivalente a:')
    pdf.formula('(1) <grad_f(x) - grad_f(y), x-y> >= 0  para todo x,y')
    pdf.formula('(2) f(x) >= f(y) + <grad_f(y), x-y>  para todo x,y  (el grafico esta sobre el plano tangente)')
    pdf.titulo_sub2('Propiedades de composicion:')
    pdf.bullet('Si g:R->R convexa, entonces f(w) = g(<w,x>+b) es convexa (composicion con afin).')
    pdf.bullet('Max de convexas es convexa: M(x) = max_i f_i(x).')
    pdf.bullet('Suma de convexas es convexa: S(x) = sum_i f_i(x).')
    pdf.titulo_sub2('Ejemplos en Aprendizaje:')
    pdf.formula('Regresion lineal: q(w) = (<w,x>-y)^2  es convexa (g(a)=a^2 o a=<w,x>-y lineal afin)')
    pdf.formula('Regresion logistica: q(w) = log(1+exp(-y*<w,x>))  es convexa (g(a)=log(1+e^a) y h(w)=-y<w,x>)')

    pdf.titulo_subseccion('6.2 Funciones Lipschitz')
    pdf.definicion('Funcion rho-Lipschitz',
        'f:R^d->R^k es rho-Lipschitz si para todo w,z in R^d:\n  ||f(w)-f(z)|| <= rho*||w-z||')
    pdf.parrafo('Si ||grad_f(x)|| <= rho para todo x, entonces f es rho-Lipschitz (dem: valor medio + Cauchy-Schwarz).')
    pdf.formula('Ejemplo: f(w) = <v,w>+b  es ||v||-Lipschitz  (|f(w)-f(z)| = |<v,w-z>| <= ||v||*||w-z||)')
    pdf.formula('Funcion softplus: f(x) = log(1+exp(x))  es 1-Lipschitz  (f\'(x) = e^x/(1+e^x) <= 1)')
    pdf.formula('Composicion: g1 rho1-Lipschitz, g2 rho2-Lipschitz => g1 o g2 es rho1*rho2-Lipschitz')

    pdf.titulo_subseccion('6.3 Funciones Beta-Suaves')
    pdf.definicion('Funcion beta-suave',
        'f diferenciable es beta-suave si grad_f es beta-Lipschitz:\n  ||grad_f(w) - grad_f(z)|| <= beta*||w-z||')
    pdf.teorema('Propiedad de Suavidad',
        'Si f es beta-suave: |f(w) - f(z) - <grad_f(z), w-z>| <= (beta/2)*||w-z||^2')
    pdf.formula('g(a)=a^2 es 2-suave  |  softplus log(1+e^x) es 1/4-suave')

    pdf.titulo_subseccion('6.4 Funciones Autoacotadas')
    pdf.teorema('Funciones Autoacotadas',
        'Si f es beta-suave y no-negativa, tomando w=z-(1/beta)*grad_f(z) en la propiedad de suavidad:\n  f(w) <= f(z) - (1/(2*beta))*||grad_f(z)||^2\nComo f(w)>=0: ||grad_f(z)||^2 <= 2*beta*f(z)\nf que satisface esto con beta=gamma/2 se dice gamma-autoacotada.')
    pdf.formula('||grad_f(z)||^2 <= 2*beta*f(z)  =>  f es 2*beta-autoacotada')

    pdf.titulo_subseccion('6.5 Problemas de Aprendizaje Convexo')
    pdf.definicion('Problema de Aprendizaje Convexo',
        'Tupla (H,Z,l) donde H es convexo y para todo z in Z, la funcion h -> l(h,z) es convexa y no-negativa.')
    pdf.parrafo('El ERM es un problema de optimizacion convexa (funcion objetivo convexa, H convexo).')

    pdf.titulo_subseccion('6.6 La Convexidad NO basta para PAC Learning')
    pdf.teorema('Teorema: Convexidad Insuficiente',
        'Un problema de aprendizaje convexo no es automaticamente PAC learnable.\nContraejemplo: regresion lineal homogenea en d=1 (H=R, l(w,x,y)=(wx-y)^2) no es PAC learnable.')
    pdf.demostracion('Se construyen dos distribuciones D1 y D2 con ejemplos s1=(1,0) y s2=(gamma,-1), gamma=ln(10/9)/(2m).\nD1: P(s1)=gamma, P(s2)=1-gamma. D2: P(s2)=1.\nProb de que m muestras bajo D1 sean todas s2: (1-gamma)^m >= exp(-2*gamma*m) = 9/10.\nLuego D1 y D2 son indistinguibles con prob>=0.9.\nErrores: L_D1(w) = w^2*gamma + (w*gamma+1)^2*(1-gamma), L_D2(w) = (w*gamma+1)^2.\nCaso w < -1/(2*gamma): L_D1(w) >= w^2*gamma >= 1/(4*gamma) >> 1/100 = eps. Falla en D1.\nCaso w >= -1/(2*gamma): L_D2(w) >= 1/4 >> eps. Falla en D2. Contradiccion.')

    pdf.pregunta_examen('6.1',
        'Define funcion convexa, rho-Lipschitz y beta-suave. Da un ejemplo de cada una en el contexto de aprendizaje.',
        'Convexa: f(lambda*x+(1-lambda)*y) <= lambda*f(x)+(1-lambda)*f(y). Ejemplo: perdida cuadratica.\nLipschitz: ||f(w)-f(z)|| <= rho*||w-z||. Ejemplo: perdida absoluta con ||x||<=rho.\nBeta-suave: ||grad_f(w)-grad_f(z)|| <= beta*||w-z||. Ejemplo: perdida cuadratica es 2||x||^2-suave.')

    pdf.pregunta_examen('6.2',
        'Enuncia y demuestra el teorema de que "la convexidad no basta para PAC learning".',
        'Enunciar el contraejemplo con regresion lineal homogenea 1D. Key: construir D1,D2 indistinguibles con prob>=0.9. Analizar los dos casos para el peso w retornado por cualquier algoritmo deterministico y mostrar que falla en alguna distribucion.')


def semana7(pdf):
    pdf.add_page()
    pdf.titulo_seccion('7', 'SEMANA 7: RLM, Estabilidad y Garantias CLB/CSB')

    pdf.titulo_subseccion('7.1 Tipos de Problemas Convexos Aprendibles')
    pdf.definicion('Problema CLB (Convexo-Lipschitz-Acotado)',
        'Parametros rho y B:\n  (1) H convexo con ||w|| <= B para todo w in H\n  (2) Para todo z in Z: l(.,z) es convexa y rho-Lipschitz\nEjemplo: regresion con l(w,x,y)=|<w,x>-y|, ||x||<=rho, ||w||<=B.')
    pdf.definicion('Problema CSB (Convexo-Suave-Acotado)',
        'Parametros beta y B:\n  (1) H convexo con ||w|| <= B para todo w in H\n  (2) Para todo z in Z: l(.,z) es convexa, no-negativa y beta-suave\nEjemplo: regresion cuadratica con ||x||<=beta/2, ||w||<=B.')

    pdf.titulo_subseccion('7.2 Funciones de Perdida Surrogate')
    pdf.definicion('Perdida Surrogate',
        'Cuando l no es convexa, se reemplaza por l_s convexa con l <= l_s.\nEjemplo: clasificacion binaria con semiespacios:\n  l(w,x,y) = 1_{y*<w,x><=0}  (no convexa)\n  l_s(w,x,y) = max(0, 1-y*<w,x>)  (hinge loss, SI convexa, l<=l_s)')
    pdf.formula('l_s(w,x,y) = max{0, 1 - y*<w,x>}  (Hinge Loss)')
    pdf.parrafo('Error de optimizacion: min L_D^s(w) - min L_D(w). Mide cuanto se pierde por usar el surrogate.')
    pdf.formula('L_D^s(A(S)) <= min_{w in H} L_D(w) + (min L_D^s - min L_D) + eps')

    pdf.titulo_subseccion('7.3 Regularizacion de Tikhonov y RLM')
    pdf.definicion('Regularizacion de Tikhonov',
        'Dado f:H->R y lambda>0:\n  min { f(w) + lambda*||w||_2^2 : w in H }')
    pdf.definicion('RLM (Regularized Loss Minimization)',
        'Cuando f = L_S, se llama RLM al esquema:\n  A(S) = argmin_{w in R^d} { L_S(w) + lambda*||w||_2^2 }')
    pdf.formula('RLM regresion lineal: min_{w in R^d} { lambda*||w||^2 + (1/m)*sum_i (<w,xi>-yi)^2 }')
    pdf.formula('Solucion unica: w* = (lambda*m*I + A)^{-1} * b\ndonde A = sum_i xi*xi^T, b = sum_i yi*xi')

    pdf.titulo_subseccion('7.4 Estabilidad Previene Overfitting')
    pdf.parrafo('El overfitting ocurre cuando L_D(A(S)) - L_S(A(S)) es grande.')
    pdf.teorema('Identidad Fundamental de Estabilidad',
        'E_{S~D^m}[L_D(A(S)) - L_S(A(S))] = E_{(S,z\')~D^{m+1}, i~U_m}[l(A(S^i),zi) - l(A(S),zi)]\ndonde S^i = (z1,...,z_{i-1},z\',z_{i+1},...,zm): reemplaza zi por z\'.')
    pdf.definicion('Algoritmo Estable',
        'A es estable con tasa eps(m) (decreciente) si para toda D y m:\n  E_{(S,z\')~D^{m+1}, i~U_m}[l(A(S^i),zi) - l(A(S),zi)] <= eps(m)')

    pdf.titulo_subseccion('7.5 Tikhonov Estabiliza: Funciones Fuertemente Convexas')
    pdf.definicion('Funcion lambda-Fuertemente Convexa',
        'f es lambda-fuertemente convexa si:\n  f(alpha*x+(1-alpha)*y) <= alpha*f(x)+(1-alpha)*f(y) - (lambda/2)*alpha*(1-alpha)*||x-y||^2')
    pdf.titulo_sub2('Lemas clave:')
    pdf.formula('Lema (1): h(w) = lambda*||w||^2 es 2*lambda-fuertemente convexa')
    pdf.formula('Lema (2): f convexa + g lambda-fconv => f+g es lambda-fconv')
    pdf.formula('Lema (3): f lambda-fconv, u minimizador => f(w) - f(u) >= (lambda/2)*||w-u||^2')

    pdf.parrafo('RLM: f_{lambda,S}(w) = L_S(w) + lambda*||w||^2 es 2*lambda-fuertemente convexa (Lema 1+2).')
    pdf.formula('f_{lambda,S}(v) - f_{lambda,S}(A(S)) >= lambda*||v-A(S)||^2  (Lema 3)')

    pdf.titulo_sub2('Desigualdad central (Desigualdad 4):')
    pdf.formula('lambda*||A(S)-A(S^i)||^2 <= (1/m)*(l(A(S^i),zi)-l(A(S),zi)) + (1/m)*(l(A(S),z\')-l(A(S^i),z\'))')

    pdf.titulo_sub2('Caso perdida rho-Lipschitz:')
    pdf.formula('l(A(S^i),zi) - l(A(S),zi) <= rho*||A(S^i)-A(S)||\n=> lambda*||A(S)-A(S^i)||^2 <= (2*rho/m)*||A(S^i)-A(S)||\n=> ||A(S)-A(S^i)|| <= 2*rho/(m*lambda)\n=> l(A(S^i),zi)-l(A(S),zi) <= 2*rho^2/(m*lambda)')
    pdf.formula('RLM estable con tasa eps(m) = 2*rho^2 / (m*lambda)  [caso Lipschitz]')

    pdf.titulo_sub2('Caso perdida beta-suave:')
    pdf.formula('RLM estable con tasa eps(m) = 32*beta*C / (m*lambda)  [caso suave, bajo condiciones]')

    pdf.titulo_subseccion('7.6 Tradeoff Overfitting y Desigualdad del Oraculo')
    pdf.teorema('Desigualdad del Oraculo (Caso CLB)',
        'Si la perdida es convexa y rho-Lipschitz, para todo lambda>0 y w in R^d:\n  E[L_D(A(S))] <= L_D(w) + lambda*||w||^2 + 2*rho^2/(m*lambda)')
    pdf.formula('E[L_D(A(S))] <= L_D(w) + lambda*||w||^2 + 2*rho^2/(m*lambda)')

    pdf.teorema('Garantia PAC para Problemas CLB',
        'Sea (H,Z,l) tarea CLB con parametros rho y B. Con lambda* = sqrt(2*rho^2/(m*B^2)):\n  E[L_D(A(S))] <= min_{w in H} L_D(w) + rho*B*sqrt(8/m)')
    pdf.formula('lambda* = sqrt(2*rho^2/(m*B^2))\nE[L_D(A(S))] <= min_{w in H} L_D(w) + rho*B*sqrt(8/m)')

    pdf.pregunta_examen('7.1',
        'Enuncia y demuestra la Desigualdad del Oraculo para problemas CLB.',
        'Enunciar: E[L_D(A(S))] <= L_D(w) + lambda*||w||^2 + 2*rho^2/(m*lambda) para todo w.\nClave: E[L_S(A(S))] <= L_D(w)+lambda*||w||^2 (porque A(S) minimiza L_S+lambda*||.||^2, y la estabilidad acotan la diferencia). Luego optimizar lambda => lambda*=sqrt(2*rho^2/(m*B^2)) => cota rho*B*sqrt(8/m).')

    pdf.pregunta_examen('7.2',
        'Explica el tradeoff entre estabilidad y overfitting en RLM. ¿Por que aumentar lambda puede ser contraproducente?',
        'E[L_D(A(S))] = E[L_S(A(S))] + E[L_D-L_S]. El primer termino crece con lambda (mas regularizacion => peor ajuste en datos), el segundo decrece con lambda (mas estable => menos overfitting). El lambda optimo balancea ambos terminos.')

    pdf.pregunta_examen('7.3',
        '¿Que es una funcion lambda-fuertemente convexa? ¿Por que la regularizacion de Tikhonov induce convexidad fuerte?',
        'f lambda-fconv: f(alpha*x+(1-alpha)*y) <= alpha*f(x)+(1-alpha)*f(y) - (lambda/2)*alpha*(1-alpha)*||x-y||^2. Tikhonov: lambda*||w||^2 es 2*lambda-fconv (Lema 1). L_S convexa + lambda*||.||^2 fuertemente convexa = L_S+lambda*||.||^2 es lambda-fconv (Lema 2). Esto asegura unicidad del minimizador y estabilidad.')


def formulario(pdf):
    pdf.add_page()
    pdf.titulo_seccion('8', 'FORMULARIO RAPIDO - Todas las Formulas Clave')

    pdf.titulo_subseccion('Error y Riesgo')
    pdf.formula('Error real (riesgo): L_{D,f}(h) = D({x: h(x)!=f(x)})')
    pdf.formula('Error empirico:      L_S(h) = (1/m)*|{i: h(xi)!=yi}|')
    pdf.formula('Riesgo con perdida:  L_D(h) = E_D[l(h,z)]')
    pdf.formula('ERM:                 h_S = argmin_{h in H} L_S(h)')

    pdf.titulo_subseccion('PAC Learning')
    pdf.formula('Realizacion - sample complexity:  m >= (1/eps)*ln(|H|/delta)')
    pdf.formula('Agnostico - sample complexity:    m >= (2/eps^2)*log(2|H|/delta)')
    pdf.formula('PAC agnostico garantia:           L_D(h) <= min_{g in H} L_D(g) + eps  con prob >= 1-delta')

    pdf.titulo_subseccion('Desigualdades Fundamentales')
    pdf.formula('Hoeffding: P(|mu - (1/m)*sum theta_i| > eps) <= 2*exp(-2*m*eps^2/(b-a)^2)')
    pdf.formula('Cota de Union: P(union Ai) <= sum P(Ai)')
    pdf.formula('Desigualdad util: 1-x <= exp(-x) para x in (0,1)')
    pdf.formula('Markov:  P(|X| > t) <= E[|X|]/t')
    pdf.formula('Cauchy-Schwarz: <u,v> <= ||u||*||v||')

    pdf.titulo_subseccion('Perceptron')
    pdf.formula('Actualizacion: w^(t) = w^(t-1) + y*(x,1)')
    pdf.formula('B_S = min{||w||: y_i*<w,(xi,1)>>=1 para todo i}')
    pdf.formula('R_S = max_i ||(xi,1)||_2')
    pdf.formula('Cota iteraciones: T <= R_S^2 * B_S^2')

    pdf.titulo_subseccion('Regresion Lineal')
    pdf.formula('ERM: min_{w in R^{d+1}} (1/m)*sum_i (<w,(xi,1)>-yi)^2')
    pdf.formula('Solucion: Aw=q  con A=sum_i (xi,1)(xi,1)^T, q=sum_i yi(xi,1)')
    pdf.formula('Si A invertible: w=A^{-1}q. Si singular: w=A^+*q (Moore-Penrose)')

    pdf.titulo_subseccion('Regresion Logistica')
    pdf.formula('Sigmoide: phi_sig(alpha) = 1/(1+exp(-alpha))')
    pdf.formula('Perdida: l(hw,z,y) = log(1+exp(-y*<w,z>))')
    pdf.formula('ERM: min_w sum_i log(1+exp(-yi*<w,(xi,1)>))')

    pdf.titulo_subseccion('Dimension VC')
    pdf.formula('Umbrales R: VCdim = 1')
    pdf.formula('Intervalos R: VCdim = 2  (union k-intervalos: VCdim = 2k)')
    pdf.formula('Clases finitas: VCdim <= log2(|H|)')
    pdf.formula('Clasificadores lineales R^d: VCdim = d+1')
    pdf.formula('Sauer-Shelah: tau_H(m) <= (em/d)^d  para m >= d+1, d=VCdim(H)')
    pdf.formula('Lema 2: |L_S(h)-L_D(h)| <= (4+sqrt(log(tau_H(2m)))) / (delta*sqrt(2m))')

    pdf.titulo_subseccion('Convexidad, Lipschitz y Suavidad')
    pdf.formula('Convexa: f(lambda*x+(1-lambda)*y) <= lambda*f(x)+(1-lambda)*f(y)')
    pdf.formula('Convexa (diferenciable equivalencia): <grad_f(x)-grad_f(y), x-y> >= 0')
    pdf.formula('rho-Lipschitz: ||f(w)-f(z)|| <= rho*||w-z||')
    pdf.formula('beta-suave: |f(w)-f(z)-<grad_f(z),w-z>| <= (beta/2)*||w-z||^2')
    pdf.formula('Autoacotada: ||grad_f(z)||^2 <= 2*beta*f(z)  (si beta-suave y no-negativa)')

    pdf.titulo_subseccion('RLM y Garantias')
    pdf.formula('RLM regresion: w* = (lambda*m*I + A)^{-1} * b')
    pdf.formula('lambda-fconv: f(alpha*x+(1-alpha)*y) <= ... - (lambda/2)*alpha*(1-alpha)*||x-y||^2')
    pdf.formula('Lema 3 (fconv): f(w)-f(u) >= (lambda/2)*||u-w||^2  (u minimizador)')
    pdf.formula('Estabilidad Lipschitz: eps(m) = 2*rho^2/(m*lambda)')
    pdf.formula('Estabilidad Suave:     eps(m) = 32*beta*C/(m*lambda)  (bajo condiciones)')
    pdf.formula('Oraculo: E[L_D(A(S))] <= L_D(w) + lambda*||w||^2 + 2*rho^2/(m*lambda)')
    pdf.formula('CLB garantia: lambda*=sqrt(2rho^2/(mB^2)) => E[L_D] <= min L_D(w) + rho*B*sqrt(8/m)')
    pdf.formula('Hinge loss (surrogate): l_s(w,x,y) = max(0, 1-y*<w,x>)')


def preguntas_examen(pdf):
    pdf.add_page()
    pdf.titulo_seccion('9', 'PREGUNTAS TIPO EXAMEN CON SOLUCIONES')

    pdf.titulo_subseccion('9.1 Preguntas de Demostracion')

    pdf.pregunta_examen('9.1',
        'Demuestra que E_{S~D^m}[L_S(h)] = L_{D,f}(h) para cualquier h fija.',
        'L_S(h)=(1/m)*sum_i I[h(xi)!=f(xi)]. E[L_S(h)] = (1/m)*sum_i E[I[h(xi)!=f(xi)]] = (1/m)*sum_i L_{D,f}(h) = L_{D,f}(h).\nUso: linealidad de esperanza + muestras i.i.d.')

    pdf.pregunta_examen('9.2',
        'Prueba que si H es PAC learnable entonces tambien es gamma-learnable para gamma in (0,0.5).',
        'PAC: para eps=0.5-gamma, delta dados, m>=m_H(0.5-gamma,delta) => L_{D,f}(h)<=0.5-gamma con prob>=1-delta. Esto es exactamente la def de gamma-learnable. Basta tomar m_H^gamma(delta) = m_H(0.5-gamma, delta).')

    pdf.pregunta_examen('9.3',
        'Demuestra el Lema de Sauer-Shelah por induccion para m=1 y describe la idea general.',
        'Para m=1: |H_C|=2 si H aplasta {c1}, |H_C|=1 si no. sum_{i=0}^d C(1,i)>=2 ya que d>=1. Idea general induccion: separar c1, definir Q0 y Q1, ver Q0=H_{C\'}, Q1=H_{C\'}^ (clase reducida), |H_C|=|Q0|+|Q1| <= subconjuntos sin c1 + subconjuntos con c1 = todos subconjuntos de C aplastados por H.')

    pdf.pregunta_examen('9.4',
        'Prueba la Desigualdad del Oraculo: E[L_D(A(S))] <= L_D(w) + lambda*||w||^2 + 2*rho^2/(m*lambda).',
        'Paso 1: E[L_S(A(S))] <= L_D(w)+lambda*||w||^2. Por def RLM: L_S(A(S))+lambda*||A(S)||^2 <= L_S(w)+lambda*||w||^2. Tomando esperanza: E[L_S+lambda||A||^2] <= L_D(w)+lambda||w||^2.\nPaso 2: Por estabilidad Lipschitz: E[L_D(A(S))-L_S(A(S))] <= 2*rho^2/(m*lambda).\nSuma: E[L_D] = E[L_S] + E[L_D-L_S] <= L_D(w)+lambda||w||^2 + 2*rho^2/(m*lambda).')

    pdf.titulo_subseccion('9.2 Preguntas Conceptuales')

    pdf.pregunta_examen('9.5',
        '¿Cual es la diferencia entre error de aproximacion, error de estimacion y error de optimizacion?',
        'Error de aproximacion: min_{w in H} L_D(w) - L_D(w*). Cuanto pierde la clase H vs el predictor optimo global.\nError de estimacion: L_D(h_S) - min_{w in H} L_D(w). Cuanto pierde el algoritmo vs el optimo en H.\nError de optimizacion: min L_D^s(w) - min L_D(w). Cuanto pierde el surrogate convexo vs la perdida original.')

    pdf.pregunta_examen('9.6',
        '¿Por que en clasificacion binaria VCdim finita es equivalente a PAC learnable, pero en regresion convexidad no implica PAC learnable?',
        'En clasificacion: Teorema Fundamental demuestra la equivalencia gracias a convergencia uniforme (Lema 2 + Sauer). En regresion: espacio de hipotesis infinito, perdida no acotada, no se puede controlar tau_H del mismo modo. El contraejemplo de regresion lineal homogenea 1D muestra que convexidad no garantiza aprendizaje.')

    pdf.pregunta_examen('9.7',
        'Sea H una clase con VCdim=d. ¿Cuantas muestras necesitas para PAC learning agnostico con eps,delta?',
        'Por Teorema Fundamental (via Lema 2 + Sauer): m >= max{d, (d/2)*e^{16/d-1}, (8d/(delta^2*eps^2))*log(4d/(delta^2*eps^2)) + ...}. Orden de magnitud: m = O(d/(delta^2*eps^2) * log(d/(delta^2*eps^2))).')

    pdf.pregunta_examen('9.8',
        '¿Que es la funcion de crecimiento tau_H y como se relaciona con VCdim?',
        'tau_H(m) = max_{|C|=m} |H_C|. Para m<=VCdim: tau_H(m)=2^m (exponencial). Para m>VCdim=d: Sauer-Shelah => tau_H(m)<=(em/d)^d (polinomial). Esta transicion de exponencial a polinomial es la clave para PAC learning.')

    pdf.pregunta_examen('9.9',
        'Explica la construccion del algoritmo Boosting (de la Interrogacion 1). ¿Que garantiza?',
        'Dado gamma-learner A, construye predictor B(x)=sign(sum_t wt*ht(x)) con T rondas.\nCada ronda: entrena ht con distribucion mu_t repondereada, wt=(1/2)*ln((1-eps_t)/eps_t).\nGarantia: L_S(B) <= exp(-2T*gamma^2) con prob >= 1-delta*T.\nEsto muestra que gamma-learning es equivalente a PAC learning (se puede reducir error empirico arbitrariamente).')


def ejercicios_auxiliares(pdf):
    pdf.add_page()
    pdf.titulo_seccion('10', 'EJERCICIOS DE AUXILIARES (Enunciados y Soluciones)')

    pdf.titulo_subseccion('Auxiliar 1 - Introduccion y ERM')

    pdf.titulo_sub2('P1: Framework de Aprendizaje')
    pdf.parrafo('Escribe en el framework (X, Y, f, data) los siguientes casos:')
    pdf.bullet('Reconocimiento de digitos escritos a mano')
    pdf.bullet('Deteccion de spam en correos')
    pdf.bullet('Prediccion del clima del siguiente dia')
    pdf.titulo_sub2('Solucion:')
    pdf.formula('Digitos: X = imagenes (R^784), Y = {0,...,9}, f = clasificacion real, data = MNIST (pares imagen-etiqueta)\nSpam: X = correos como vectores (frecuencia palabras, etc.), Y = {+1,-1}, f = regla real spam/no-spam\nClima: X = vectores meteorologicos (temp, presion...), Y = R o categorias, f = dinamica atmosferica real')

    pdf.titulo_sub2('P2: E[L_S(h)] = L_{D,f}(h)')
    pdf.parrafo('Demostracion (ver pregunta examen 9.1 arriba para solucion completa).')

    pdf.titulo_sub2('P3: Cota de Union + Hoeffding')
    pdf.parrafo('Enunciado: Para H={h1,...,hm} finita, si h* in H minimiza L_S, probar:')
    pdf.formula('P(|L_{D,f}(h*) - L_S(h*)| > eps) <= 2*m*exp(-2*eps^2*n)')
    pdf.titulo_sub2('Solucion:')
    pdf.formula('h* depende de S => no se puede aplicar Hoeffding directamente a h*.\nP(|L(h*)-L_S(h*)|>eps) <= P(union_{h in H} |L(h)-L_S(h)|>eps)\n                         <= sum_{h in H} P(|L(h)-L_S(h)|>eps)  [cota union]\n                         <= sum_{h in H} 2*exp(-2*eps^2*n)     [Hoeffding para h fija]\n                         = 2*m*exp(-2*eps^2*n)')

    pdf.titulo_subseccion('Auxiliar 2 - PAC Learning')

    pdf.titulo_sub2('P1: H1 (semiplanos) vs H2 (poligonos convexos)')
    pdf.bullet('H2 tiene mayor poder de representacion (puede representar regiones no lineales).')
    pdf.bullet('H2 se adapta mejor a formas geometricas complejas.')
    pdf.bullet('H2 necesita mas muestras para generalizar (mayor complejidad => mas datos requeridos).')
    pdf.bullet('"Mas expresiva no es mejor": mayor H => mas riesgo de overfitting, mayor sample complexity.')
    pdf.bullet('PAC learnable requiere que para cualquier eps,delta existe m finito. H2 puede tener VCdim mayor.')

    pdf.titulo_sub2('P2: Calculos con H = {h1,h2,h3,h4}')
    pdf.formula('L_D(h1)=0, L_D(h2)=0.1, L_D(h3)=0.2, L_D(h4)=0.3, m=10\n\nP(L_S(hi)=0) = (1-L_D(hi))^10:\n  h1: (1-0)^10 = 1.0\n  h2: (0.9)^10 ~ 0.349\n  h3: (0.8)^10 ~ 0.107\n  h4: (0.7)^10 ~ 0.028\n\nInterpretacion: h2 con error real 0.1 tiene 35% de aparecer perfecta en muestra de 10.\n=> ERM podria elegir h2 en vez de h1 aunque h1 es la real perfecta.')
    pdf.formula('Cota m_H(0.1, 0.05) <= (1/0.1)*ln(4/0.05) = 10*ln(80) ~ 43.8\n=> m >= 44 muestras para PAC learning con eps=0.1, delta=0.05 en H.')

    pdf.titulo_subseccion('Auxiliar 3 - Modelos Lineales')

    pdf.titulo_sub2('P1: Esferas como Perceptron')
    pdf.parrafo('Esfera: {x in R^n : ||x-x0||^2 <= r^2} = {x : ||x||^2 - 2*x0^T*x + ||x0||^2 - r^2 <= 0}.')
    pdf.formula('Definir vector aumentado: x_tilde = (||x||^2, x1, ..., xn, 1)\nVector de pesos: w = (1, -2*x0[1], ..., -2*x0[n], ||x0||^2-r^2)\nEntonces: <w, x_tilde> = ||x||^2 - 2*x0^T*x + ||x0||^2 - r^2 = ||x-x0||^2 - r^2\n=> h(x) = 1 si ||x-x0||^2 <= r^2 <=> sign(-<w,x_tilde>) = +1\nEs un semispacio en R^{n+1} => se puede representar como Perceptron.')

    pdf.titulo_subseccion('Auxiliar 3 - Dimension VC')

    pdf.titulo_sub2('P2: VCdim de union de k intervalos = 2k')
    pdf.formula('Aplasta 2k elementos: {a1,b1,...,ak,bk} con a1<b1<...<ak<bk.\nCualquier etiquetado se logra: para etiquetar ai=1,bi=0 o ai=0,bi=1 o ambos 1 o ambos 0\nbasta ajustar los k intervalos. Los 2^{2k} etiquetados son posibles.\n\nNo aplasta 2k+1: con 2k+1 puntos ordenados c1<...<c_{2k+1}, el patron\n(1,0,1,0,...,1) con k+1 unos alternados requeriria k+1 intervalos.\n=> Imposible con solo k intervalos.')

    pdf.titulo_sub2('P3: VCdim del hipercubo {0,1}^n con paridades')
    pdf.formula('h_I(x_bar) = (sum_{i in I} xi) mod 2\nVCdim = n.\nAplasta los n vectores de base canonica {e1,...,en}:\n  Para etiquetado y=(y1,...,yn), tomar I={i: yi=1} => h_I(ej) = 1 si j in I = yj.\n  Hay 2^n subconjuntos I y 2^n funciones posibles sobre {e1,...,en} => aplastar.')

    pdf.titulo_subseccion('Auxiliar 5 - Intervalos y Convexidad')

    pdf.titulo_sub2('P1(b): L_S(a,b) no convexa')
    pdf.formula('S = {(-1,1),(0,0),(1,1)}, L_S(a,b)=(1/3)*(1[h_{a,b}(-1)!=1]+1[h_{a,b}(0)!=0]+1[h_{a,b}(1)!=1])\n\nTomar dos soluciones optimas: (a1,b1)=(-2,2) con L_S=1/3 (cubre -1 y 1 pero tambien 0)\n     y (a2,b2)=(-2,-0.5): cubre -1 pero no 0 ni 1 => L_S=2/3... \nLa no-convexidad se puede mostrar encontrando (a1,b1),(a2,b2) con L_S baja\npero el punto medio ((a1+a2)/2,(b1+b2)/2) tiene L_S mayor. \nLa funcion indicadora no es convexa en los parametros (a,b).')

    pdf.titulo_sub2('P1(c): VCdim=2 => PAC learnable, pero ERM no convexo')
    pdf.parrafo('VCdim(H1)=2 (calculado antes). Por Teorema Fundamental => H1 es PAC learnable con convergencia uniforme.')
    pdf.parrafo('Sin embargo, el ERM parametrizado por (a,b) NO es convexo (parte b). Esto no impide aprender: existen algoritmos no-basados en optimizacion convexa que minimizan el error empirico (busqueda exhaustiva en intervalos, que se puede hacer eficientemente). La no-convexidad del problema de optimizacion NO implica que la clase no sea PAC learnable.')

    pdf.ln(4)
    pdf.set_fill_color(240, 250, 240)
    pdf.set_font('Helvetica', 'B', 10)
    pdf.set_text_color(0, 100, 0)
    pdf.multi_cell(pdf.epw, 6, 'FIN DEL DOCUMENTO - Buena suerte en el examen!', fill=True, align='C')
    pdf.set_text_color(0, 0, 0)


def main():
    print("Generando apuntes IMT2260...")
    pdf = ApuntesPDF()

    # Pagina de titulo
    pdf.set_font('Helvetica', 'B', 24)
    pdf.set_text_color(30, 60, 120)
    pdf.ln(30)
    pdf.cell(0, 15, 'IMT2260', align='C', new_x='LMARGIN', new_y='NEXT')
    pdf.set_font('Helvetica', 'B', 18)
    pdf.cell(0, 10, 'Teoria del Aprendizaje Automatico', align='C', new_x='LMARGIN', new_y='NEXT')
    pdf.ln(5)
    pdf.set_draw_color(30, 60, 120)
    pdf.set_line_width(1)
    pdf.line(40, pdf.get_y(), 170, pdf.get_y())
    pdf.set_line_width(0.2)
    pdf.ln(10)
    pdf.set_font('Helvetica', 'B', 16)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, 'APUNTES COMPLETOS PARA EXAMEN', align='C', new_x='LMARGIN', new_y='NEXT')
    pdf.ln(5)
    pdf.set_font('Helvetica', '', 12)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 8, 'Semanas 1-7 | Todas las Formulas | Preguntas Tipo Examen', align='C', new_x='LMARGIN', new_y='NEXT')
    pdf.ln(3)
    pdf.cell(0, 8, 'Basado en apuntes oficiales del curso (Prof. V. Verdugo, PUC 2026)', align='C', new_x='LMARGIN', new_y='NEXT')
    pdf.ln(20)
    pdf.set_fill_color(255, 250, 220)
    pdf.set_font('Helvetica', 'B', 11)
    pdf.set_text_color(120, 80, 0)
    pdf.multi_cell(pdf.epw, 7, 'DOCUMENTO AUTORIZADO PARA EL EXAMEN\nContiene: Teoria completa * Formulas * Demostraciones * Preguntas tipo examen con soluciones * Ejercicios de auxiliares', fill=True, align='C')
    pdf.set_text_color(0, 0, 0)

    # Indice
    crear_indice(pdf)

    # Contenido por semana
    semana1(pdf)
    semana2(pdf)
    semana3(pdf)
    semana4(pdf)
    semana5(pdf)
    semana6(pdf)
    semana7(pdf)

    # Formulario y preguntas
    formulario(pdf)
    preguntas_examen(pdf)
    ejercicios_auxiliares(pdf)

    # Guardar
    output_path = r'C:\code\claude\IMT2260_Apuntes_Examen.pdf'
    pdf.output(output_path)
    print(f"PDF generado: {output_path}")
    print(f"Total de paginas: {pdf.page}")


if __name__ == '__main__':
    main()

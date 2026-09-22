# Ejercicio 2. Investigación: Teoría de la Computación

## ¿Qué es la Teoría de la Computación?
La Teoría de la Computación es la rama de las matemáticas y las ciencias de la computación que estudia qué problemas pueden ser resueltos mediante un algoritmo, qué tan eficientemente pueden resolverse y qué modelos matemáticos son necesarios para procesarlos. Sipser (2012) la define como el estudio de las capacidades y limitaciones fundamentales de las computadoras. Por otro lado, Hopcroft, Motwani y Ullman (2006) la plantean más desde el enfoque de los modelos formales, definiéndola como el estudio de los lenguajes formales y los autómatas que los reconocen. Comparando ambas, Sipser se enfoca más en los límites absolutos del cómputo (lo que se puede y no se puede resolver), mientras que Hopcroft se centra en las abstracciones mecánicas (las máquinas) que procesan la información.

## Orígenes
Los orígenes de la teoría se remontan a principios del siglo XX con el *programa de Hilbert*, el cual buscaba formalizar todas las matemáticas sobre una base axiomática sólida y completa. De aquí se derivó el *Entscheidungsproblem* (problema de decisión), que preguntaba si existía un procedimiento mecánico general para determinar la validez de cualquier afirmación matemática (Penrose, 1989). A la par, surgieron paradojas en la lógica matemática (como la paradoja de Russell) que demostraban que la teoría de conjuntos ingenua era inconsistente. Turing y Church demostraron más tarde que el Entscheidungsproblem no tenía solución, naciendo así la teoría de la computación.

## Sus tres ramas
1. **Computabilidad:** Responde a la pregunta *"¿Es este problema resoluble por una computadora en principio?"*.
2. **Complejidad:** Responde a la pregunta *"¿Qué tan rápido o con cuánta memoria se puede resolver un problema?"* (Clasifica problemas en P, NP, etc.).
3. **Teoría de autómatas y lenguajes formales:** Responde a la pregunta *"¿Qué modelo matemático o gramática es necesario para reconocer un patrón o lenguaje específico?"*.

## La Tesis de Church-Turing
Afirma que cualquier cálculo que pueda ser realizado por un ser humano siguiendo un algoritmo lógico puede ser computado por una Máquina de Turing (Turing, 1936). Se denomina "tesis" y no "teorema" porque el concepto de "cálculo intuitivo" o "algoritmo humano" no es un término matemático formalmente demostrable. Diversos modelos computacionales se desarrollaron en la época y se demostraron matemáticamente equivalentes a la Máquina de Turing, siendo el más famoso el *Cálculo Lambda* de Alonzo Church (Sipser, 2012).

## Alfabeto, Cadena, Lenguaje y Operaciones
* **Alfabeto ($\Sigma$):** Un conjunto finito y no vacío de símbolos.
* **Cadena:** Una secuencia finita de símbolos tomados de un alfabeto.
* **Lenguaje:** Un conjunto de cadenas (puede ser infinito) formadas a partir de un alfabeto.

**Operaciones sobre cadenas y lenguajes:**
* **Concatenación:** Unir dos cadenas o lenguajes uno tras otro.
* **Potencia:** Concatenar un lenguaje consigo mismo $n$ veces ($L^n$).
* **Reflexión (Inverso):** Escribir la cadena o las cadenas de un lenguaje en orden inverso.
* **Unión, Intersección y Diferencia:** Las operaciones clásicas de teoría de conjuntos aplicadas a los elementos (cadenas) de los lenguajes.
* **Cerradura de Kleene ($\Sigma^*$):** El conjunto de todas las cadenas posibles de cualquier longitud que se pueden formar con un alfabeto, incluyendo la cadena vacía $\lambda$.
* **Cerradura Positiva ($\Sigma^+$):** Igual que Kleene, pero excluyendo la cadena vacía $\lambda$ (es decir, longitud 1 o mayor).

**¿Por qué $\Sigma^0=\{\lambda\}$?** 
Por definición, una cadena de longitud cero carece de símbolos, y la única representación formal de la ausencia de símbolos en una secuencia es la cadena vacía $\lambda$. 
La diferencia entre $\Sigma^*$ y $\Sigma^+$ radica en que $\Sigma^*$ incluye a $\lambda$ (longitud 0), mientras que $\Sigma^+$ requiere obligatoriamente al menos un carácter.

## La Jerarquía de Chomsky
Esta jerarquía, propuesta por Chomsky (1956), clasifica los lenguajes según el nivel de restricción de sus gramáticas:

| Tipo | Lenguaje / Gramática | Máquina que lo reconoce |
|---|---|---|
| Tipo 0 | Recursivamente enumerable (Sin restricciones) | Máquina de Turing |
| Tipo 1 | Dependiente del contexto | Autómata Linealmente Acotado |
| Tipo 2 | Libre de contexto | Autómata de Pila |
| Tipo 3 | Regular | Autómata Finito (AFD / AFN) |

## Autómatas Finitos y Expresiones Regulares
Un **AFD (Autómata Finito Determinista)** se define formalmente como una tupla $(Q, \Sigma, \delta, q_0, F)$ donde cada entrada en un estado lleva a un único estado destino. Un **AFN (Autómata Finito No Determinista)** es similar, pero su función de transición $\delta$ permite ir a múltiples estados o consumir la cadena vacía $\lambda$. Matemáticamente, ambos modelos son equivalentes: todo AFN puede convertirse en un AFD usando el algoritmo de construcción de subconjuntos (Hopcroft et al., 2006).

**Tres problemas reales donde se aplican las expresiones regulares:**
1. Validación de entradas en formularios web (ej. comprobar que un string cumple con el formato `usuario@dominio.com`).
2. Búsqueda y reemplazo masivo de texto en editores de código (ej. refactorizar variables en Visual Studio Code).
3. Análisis de logs de servidores para detectar intrusiones o errores (ej. extraer todas las IPs que arrojan error 404).

### Bibliografía
Chomsky, N. (1956). Three models for the description of language. *IRE Transactions on Information Theory, 2*(3), 113-124. https://doi.org/10.1109/TIT.1956.1056813
Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to automata theory, languages, and computation* (3ra ed.). Pearson.
Penrose, R. (1989). *The Emperor's New Mind: Concerning Computers, Minds, and the Laws of Physics*. Oxford University Press.
Sipser, M. (2012). *Introduction to the theory of computation* (3ra ed.). Cengage Learning.
Turing, A. M. (1936). On computable numbers, with an application to the Entscheidungsproblem. *Proceedings of the London Mathematical Society, s2-42*(1), 230-265. https://doi.org/10.1112/plms/s2-42.1.230
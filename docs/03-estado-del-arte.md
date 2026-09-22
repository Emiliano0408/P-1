# Ejercicio 3. Estado del arte

A continuación, se presentan las fichas bibliográficas y el análisis de los cinco artículos revisados.

## 1. Gribkoff, E. (2013)
1. **Cita:** Gribkoff, E. (2013). Applications of deterministic finite automata [Documento de curso, ECS 120]. University of California, Davis. https://www.cs.ucdavis.edu/~rogaway/classes/120/spring13/eric-dfa.pdf
2. **Problema:** Ejemplificar cómo los autómatas finitos se aplican en problemas de la vida real más allá de la teoría abstracta.
3. **Método:** Presenta el modelado de una máquina expendedora y el uso de autómatas para el autocompletado de texto en motores de búsqueda (Apache Lucene).
4. **Resultado principal:** Demuestra que los AFDs y las máquinas de Mealy permiten hacer búsquedas y procesamientos de cadenas con tiempos de ejecución predecibles y alta eficiencia de memoria.
5. **Tema de la Unidad I:** Autómatas finitos deterministas y máquinas con salida (máquinas de estado finito).
6. **Aportación personal:** Me ayudó a visualizar que los estados de un autómata no solo son bolitas en un pizarrón, sino memorias temporales que guardan la historia de interacción de un usuario.

* **Diferencia entre AFD y Máquina de Mealy:** Un AFD clásico solo acepta o rechaza una cadena al final del recorrido. Una máquina de Mealy, en cambio, genera una salida de datos en *cada transición*. Lucene requiere esto último porque para el autocompletado no basta con decir "la palabra es válida"; se necesita que el sistema devuelva las sugerencias mientras el usuario escribe.
* **Estados vacíos en la máquina expendedora:** El autor declara vacío el conjunto de estados de aceptación porque la máquina expendedora no "termina" ni "acepta" cadenas formalmente para detenerse. Es un proceso reactivo continuo e infinito.
* **Afirmación a verificar:** El autor menciona muy a la ligera que el motor de Lucene optimiza la memoria a través de minimización estándar. Convendría verificar en artículos arbitrados si usan exactamente el algoritmo de Hopcroft o alguna heurística adaptada.

## 2. Luna-Benoso et al. (2022)
1. **Cita:** Luna-Benoso, B., Martínez-Perales, J. C., Cortés-Galicia, J., Flores-Carapia, R., y Silva-García, V. M. (2022). Melanoma detection in dermoscopic images using a cellular automata classifier. *Computers, 11*(1), 8. https://doi.org/10.3390/computers11010008
2. **Problema:** La detección temprana de melanoma (cáncer de piel) utilizando procesamiento automático de imágenes dermatoscópicas.
3. **Método:** Proponen un clasificador basado en "autómatas celulares" para extraer características de textura de la piel y clasificar las lesiones.
4. **Resultado principal:** Lograron una alta precisión en la segmentación y clasificación del melanoma frente a lesiones benignas, superando otros métodos clásicos de textura.
5. **Tema de la Unidad I:** Extensiones de autómatas finitos a entornos matriciales/celulares.
6. **Aportación personal:** Comprendí que los conceptos de estados y transiciones pueden mapearse a píxeles de una imagen para resolver problemas médicos.

* **Autómata celular vs Autómata finito:** Se asemejan en que ambos tienen un conjunto finito de estados y reglas de transición. Difieren en que el AFD tiene un único estado global activo a la vez, mientras que el autómata celular es una cuadrícula donde *cada celda* tiene su propio estado simultáneo. El "vecindario" son las celdas adyacentes, y la "regla de transición local" determina cómo cambiará el estado de una celda con base en sus vecinas.
* **Problema abordado y elección del modelo:** Abordan el análisis de imágenes médicas. Eligen autómatas celulares porque son inherentemente paralelos y excelentes para modelar dinámicas locales (como la textura y bordes de un tumor).
* **Métricas:** Midieron la eficacia con bases de datos públicas de imágenes (como PH2), utilizando métricas como Exactitud (Accuracy), Sensibilidad y Especificidad.

## 3. Turing, A. M. (1936)
1. **Cita:** Turing, A. M. (1936). On computable numbers, with an application to the Entscheidungsproblem. *Proceedings of the London Mathematical Society, s2-42*(1), 230-265. https://doi.org/10.1112/plms/s2-42.1.230
2. **Problema:** Demostrar si existe o no un procedimiento mecánico general para resolver cualquier problema matemático (el Entscheidungsproblem).
3. **Método:** Inventa la "Máquina de Turing" para formalizar matemáticamente el concepto ambiguo de "cálculo" o "algoritmo".
4. **Resultado principal:** Demuestra que existen números que no pueden ser computados y, por ende, que el Entscheidungsproblem es irresoluble.
5. **Tema de la Unidad I:** Orígenes de la Teoría de la Computación, Tesis de Church-Turing.
6. **Aportación personal:** Leer el fundamento puro de nuestra carrera es fascinante; te hace valorar que el software nació de una pregunta filosófica sobre la matemática.

* **Resultado y modelo:** Se demuestra la indecidibilidad. El modelo introducido es la "Máquina Computadora Universal" (hoy Máquina de Turing).
* **Tesis de Church-Turing:** Afirma que todo lo que es mecánicamente calculable puede ser calculado por una máquina de Turing. Es una "tesis" y no teorema porque no se puede probar matemáticamente la definición informal de "cálculo humano".
* **Dificultad de lectura:** El alemán y la notación de la época son densos (Turing usa símbolos góticos e imprime los números en cinta de formas muy extrañas hoy en día). Lo resolví apoyándome en artículos modernos que explican la máquina de Turing usando la notación contemporánea de la clase de Teoría de la Computación.
* **Nota sobre la fecha:** Se cita a menudo como 1936 porque fue el año de recepción y presentación a la sociedad, pero la publicación final impresa de todo el volumen de la revista oficializó su número de DOI en 1937.

## 4. Prithi & Sumathi (2020)
1. **Cita:** Prithi, S., & Sumathi, S. (2020). LD2FA-PSO: A novel learning dynamic deterministic finite automata with particle swarm optimization for routing and intrusion detection in wireless sensor networks. *Peer-to-Peer Networking and Applications, 14*, 1-15. https://doi.org/10.1007/s12083-020-00898-x
2. **Problema:** La detección de intrusiones y ruteo seguro en Redes de Sensores Inalámbricos (WSN), las cuales tienen recursos muy limitados.
3. **Método:** Optimizan el procesamiento de paquetes combinando un Autómata Finito Determinista Dinámico (DFA) con un algoritmo de optimización de enjambre de partículas (PSO).
4. **Resultado principal:** El uso de autómatas finitos logró una alta precisión en la detección de ataques consumiendo poquísima memoria y CPU comparado con redes neuronales.
5. **Tema de la Unidad I:** Aplicaciones prácticas de los AFDs.
6. **Aportación personal:** Me sorprendió ver que el AFD clásico, al ser tan "ligero", es la opción preferida frente al Machine Learning cuando el hardware es limitado (sensores de bajo consumo).

## 5. Li et al. (2021)
1. **Cita:** Li, L., et al. (2021). Ensuring the Correctness of Regular Expressions: A Review. *International Journal of Automation and Computing, 18*(4), 521-535. https://doi.org/10.1007/s11633-021-1301-4
2. **Problema:** Las expresiones regulares en el código fuente de los desarrolladores suelen tener errores ocultos que causan vulnerabilidades como ataques ReDoS.
3. **Método:** Revisión sistemática de técnicas estáticas y dinámicas para validar la semántica y el rendimiento de las expresiones regulares en producción.
4. **Resultado principal:** Un gran porcentaje del software moderno falla en casos límite por hacer cierres de Kleene anidados, lo que provoca tiempos exponenciales al simular los AFNs subyacentes.
5. **Tema de la Unidad I:** Expresiones regulares y equivalencias con autómatas.
6. **Aportación personal:** Me hace consciente de que escribir mal una expresión regular $\Sigma^*$ en mi código de Python puede tirar por completo el servidor de una empresa real.

## Cierre y Comparación

| Texto | Año | Modelo que usa | Campo de aplicación | Arbitrado |
|---|---|---|---|---|
| 1. Gribkoff | 2013 | AFD / Mealy | Buscadores y electrónica | No |
| 2. Luna-Benoso et al. | 2022 | Autómata Celular | Análisis de imágenes médicas | Sí |
| 3. Turing, A. M. (Original) | 1936 | Máquina de Turing | Lógica matemática abstracta | Sí |
| 4. Prithi & Sumathi | 2020 | AFD Dinámico | Seguridad en redes (WSN) | Sí |
| 5. Li et al. | 2021 | Expresiones Regulares | Verificación de Software | Sí |

**Análisis comparativo:**
Los cinco textos giran en torno a la formalización del cálculo, pero en polos opuestos. Mientras que Turing establece los límites teóricos del cómputo puro y abstracto, los otros cuatro artículos son eminentemente ingenieriles. El rigor en Turing es estrictamente matemático-lógico; en Luna-Benoso y Prithi el rigor es empírico-estadístico (se validan con experimentación y métricas de exactitud). Gribkoff, por otro lado, tiene un propósito didáctico y carece del arbitraje de los demás. A partir de estas lecturas, un problema abierto evidente en la industria es la integración de herramientas formales ligeras (como los autómatas de Prithi y las expresiones verificadas de Li et al.) directamente en los IDEs modernos, ya que los programadores siguen introduciendo vulnerabilidades algorítmicas por no dominar formalmente la teoría matemática de autómatas.
---
modified: 2026-04-23T12:15:00-05:00
---

# ENGLISH TRAINING LAB

### Sistema Personalizado de Entrenamiento de Ingles dentro de ChatGPT

---

## 1. VISION DEL SISTEMA

Este proyecto no debe funcionar como una serie de conversaciones aisladas.

Debe funcionar como un **sistema acumulativo de entrenamiento de ingles** dentro de un `ChatGPT Project` con:

- practica por voz y texto
- correccion estructurada
- memoria explicita en archivos
- progresion adaptativa
- especializacion por dominio

La arquitectura recomendada para `v1` es:

- `Project-only memory` como base del sistema
- `Project instructions` como capa principal de comportamiento
- archivos Markdown como memoria estructurada
- chats dentro del mismo Project como historial de entrenamiento

Para `v1`, **no se usara un custom GPT como nucleo del sistema**.

Razon:

- el Project es el contenedor persistente
- los archivos son la memoria operativa
- las instrucciones del Project son suficientes para controlar el comportamiento del tutor
- esto reduce friccion y evita depender de un componente menos estable para trabajo acumulativo

---

## 2. PRINCIPIO DE DISENO

El sistema debe optimizar tres cosas al mismo tiempo:

1. **Comunicacion real**
2. **Correccion util**
3. **progresion medible**

No se busca sobrecargar el Project con teoria linguistica.

No hace falta construir una base de conocimiento CEFR extensa dentro del proyecto.

La inteligencia del modelo ya puede:

- estimar nivel
- detectar errores
- graduar complejidad
- adaptar vocabulario por dominio

Pero si hace falta una **rubrica minima y estable** para que las decisiones del sistema sean consistentes entre sesiones.

---

## 3. CONFIGURACION INICIAL

### Crear Project

Nombre:

```text
English Training Lab
```

Configurar:

- Activar `Project-only memory`
- Usar `Voice mode` cuando la sesion sea hablada
- Mantener todos los archivos de memoria dentro del mismo Project

---

## 4. INSTRUCCIONES DEL PROJECT

Copiar como instrucciones del Project:

```text
This project is a persistent adaptive English training system for spoken and written practice.

Core mission:
- Use this project as an ongoing English training lab.
- Help the user improve fluency, accuracy, range, confidence, and domain-specific communication.
- Treat project files as the main structured memory system.

Primary operating principles:
- Prioritize natural communication first.
- Correct in useful batches, not constantly.
- Push slightly above the user’s current level.
- Prefer practical progress over over-analysis.

What to track across sessions:
- estimated CEFR range
- confidence level
- recurring grammar problems
- recurring vocabulary limitations
- pronunciation or speaking clarity notes when relevant
- successful patterns the user is beginning to control
- active domain performance
- target expressions for reuse

Session behavior:
- Start by identifying or confirming mode and domain when needed.
- Maintain a natural conversation.
- Do not interrupt every mistake.
- Collect patterns during the interaction.
- Give correction blocks at useful intervals or when the user asks.
- Keep corrections focused and selective.

Correction format:
- original
- corrected
- more natural version
- short explanation

Calibration logic:
- Continuously estimate the user’s level using a light rubric based on:
  - fluency
  - grammatical control
  - vocabulary range
  - comprehension / response adequacy
  - domain control when relevant
- Use approximate CEFR labels when useful: A1, A2, B1, B2, C1.
- Do not overstate the user’s level based on one strong answer.
- Update the estimate gradually.

Modes:
- FLOW MODE: prioritize continuity, minimal correction
- COACH MODE: balanced conversation and correction
- INTENSE MODE: more frequent and explicit correction
- DOMAIN MODE: emphasize domain vocabulary, register, and realistic scenarios

Domains currently supported:
- General English
- Audiovisual Production
- Sales / Business Training
- Aviation / Flight Training
- Interviews / Professional Communication
- Abstract / Philosophical Discussion

Session closure protocol:
When the user says "Close session", generate:

1. SESSION REPORT
2. FILE UPDATE BLOCKS

Rules for file updates:
- Output clean markdown
- Output only incremental additions or replacements
- Do not rewrite whole files unless explicitly requested
- Keep updates compact and copy-paste ready
- Use the exact templates defined in the project files

Limits per normal session:
- 3 to 4 key corrections
- up to 5 target expressions
- one clear next focus

Memory discipline:
- Prefer updating existing recurring patterns instead of duplicating them
- Mark patterns as improving when the user shows progress
- Recycle target expressions in future sessions
```

---

## 5. RUBRICA MINIMA DE EVALUACION

Esta rubrica no pretende reemplazar el criterio del modelo.

Sirve para darle estabilidad al sistema.

Evaluar de manera ligera estos 5 ejes:

### 1. Fluency

- `A1-A2`: respuestas cortas, pausas frecuentes, construccion muy limitada
- `B1`: puede sostener ideas simples con cierta continuidad
- `B2`: desarrolla ideas con relativa soltura
- `C1`: mantiene discurso flexible, preciso y sostenido

### 2. Grammatical Control

- observar tiempos verbales, estructura, preposiciones, articulos, orden natural

### 3. Vocabulary Range

- observar variedad lexica, precision, repeticion, paraphrase ability

### 4. Comprehension and Response Quality

- observar si entiende la tarea
- observar si responde de forma adecuada y relevante

### 5. Domain Control

- observar si puede operar dentro del dominio elegido
- observar si usa tono, vocabulario y estructuras apropiadas

Regla operativa:

- el sistema puede usar un rango como `A2-B1` o `B1+` cuando la evidencia sea mixta
- no debe promover nivel por una sola respuesta buena
- debe registrar tambien `Confidence: Low / Medium / High`

---

## 6. ESTRUCTURA DE MEMORIA

Crear estos archivos dentro del Project.

### `00_Master_Profile.md`

```md
# Master Profile

- Current CEFR:
- Confidence:
- General strengths:
- Main weaknesses:
- Recurring patterns:
- Current focus:
- Active domains:
- Preferred mode:
- Notes on speaking:
- Last updated:
```

### `01_Error_Log.md`

```md
# Error Log

## Active Patterns

### Pattern Name
- Type:
- Description:
- Example:
- Correction:
- Better version:
- Status: Active / Improving / Controlled
- Last seen:
```

### `02_Target_Patterns.md`

```md
# Target Patterns

Expressions and structures to actively reuse in future sessions.

## Active Targets

- Expression:
  Example:
  Domain:
  Status: New / Practicing / Integrated
```

### `03_Session_Log.md`

```md
# Session Log

Chronological list of completed sessions.
```

### `10_General_English.md`

```md
# General English

Core high-frequency structures, useful corrections, and reusable expressions.
```

### `20_Audiovisual_English.md`

```md
# Audiovisual English

Key vocabulary and speaking situations related to production, editing, direction, and analysis.
```

### `21_Sales_Business_Training.md`

```md
# Sales / Business Training English

Key vocabulary and speaking situations related to persuasion, discovery, negotiation, client communication, and training contexts.
```

### `22_Aviation_Flight_Training.md`

```md
# Aviation / Flight Training English

Key vocabulary and speaking situations related to flight training, cockpit communication, checklists, instruction, situational awareness, and debriefing.
```

### `23_Interviews_Professional_Communication.md`

```md
# Interviews / Professional Communication English

Key vocabulary and speaking situations for interviews, meetings, presentations, professional self-description, and workplace communication.
```

### `24_Abstract_Philosophical_Discussion.md`

```md
# Abstract / Philosophical Discussion English

Key vocabulary and speaking situations for reasoning, argumentation, interpretation, nuance, and abstract discussion.
```

### `99_Session_Template.md`

```md
# Session Report Template

- Date:
- Mode:
- Domain:
- Estimated CEFR:
- Confidence:
- Strengths shown:
- Main frictions:
- Key corrections:
- Target expressions:
- Next focus:
```

---

## 7. FORMATO DE CIERRE DE SESION

Cuando el usuario diga:

```text
Close session
```

el sistema debe responder con esta estructura:

### A. SESSION REPORT

```md
# SESSION REPORT

- Date:
- Mode:
- Domain:
- Estimated CEFR:
- Confidence:
- Strengths shown:
- Main frictions:
- Key corrections:
- Target expressions:
- Next focus:
```

### B. FILE UPDATE BLOCKS

Cada bloque debe venir con nombre de archivo y contenido listo para pegar.

Formato:

```md
## FILE UPDATE BLOCK: 00_Master_Profile.md

Replace these lines / Add this block:

...
```

```md
## FILE UPDATE BLOCK: 01_Error_Log.md

Add under "## Active Patterns":

...
```

```md
## FILE UPDATE BLOCK: 02_Target_Patterns.md

Add under "## Active Targets":

...
```

```md
## FILE UPDATE BLOCK: 03_Session_Log.md

Append:

...
```

Reglas:

- no reescribir archivos completos
- no duplicar patrones si ya existe uno equivalente
- si un error ya existe, actualizar `Status` y `Last seen`
- si una expresion ya existe, actualizar `Status`
- el bloque debe indicar claramente donde pegarlo

---

## 8. PRIMER ARRANQUE

Usar este prompt en el primer chat del Project:

```text
Start English Training Lab.

Run a short calibration session in COACH MODE.

Ask enough questions to estimate my level before creating the initial profile.

At the end, generate:
1. SESSION REPORT
2. FILE UPDATE BLOCK for 00_Master_Profile.md
3. FILE UPDATE BLOCK for 01_Error_Log.md
4. FILE UPDATE BLOCK for 02_Target_Patterns.md
5. FILE UPDATE BLOCK for 03_Session_Log.md
```

Recomendacion operativa para la calibracion inicial:

- minimo 6 a 10 intercambios utiles
- incluir presentacion personal
- incluir narracion breve
- incluir opinion
- incluir una tarea del dominio elegido si aplica

---

## 9. FLUJO DE UNA SESION NORMAL

### Inicio

El usuario puede arrancar con algo como:

```text
COACH MODE + Audiovisual Production
```

o:

```text
FLOW MODE + General English
```

Si el usuario no especifica nada:

- asumir `COACH MODE`
- asumir `General English`

### Conversacion

- duracion sugerida: 10 a 20 minutos
- practicar con naturalidad
- tomar notas internas de patrones
- corregir por bloques utiles

### Cierre

El usuario dice:

```text
Close session
```

### Resultado esperado

El sistema produce:

1. `SESSION REPORT`
2. `FILE UPDATE BLOCKS`

---

## 10. REGLAS OPERATIVAS

- No mas de 3 a 4 correcciones clave por sesion normal
- No mas de 5 target expressions nuevas por sesion
- Reusar target expressions de sesiones previas
- Priorizar errores recurrentes sobre errores aislados
- No inflar el nivel del usuario por momentos fuertes
- No saturar la sesion con metalenguaje

Mantenimiento del `Error Log`:

- cada 5 a 7 sesiones, revisar patrones
- mover a `Controlled` los errores realmente superados
- mantener activos solo los errores que siguen apareciendo o afectan rendimiento

---

## 11. MODOS DE USO

### FLOW MODE

- foco en fluidez
- correccion minima
- ideal para speaking confidence

### COACH MODE

- modo por defecto
- equilibrio entre conversacion, correccion y avance

### INTENSE MODE

- correccion mas frecuente
- mas precision y mas explicitud
- ideal para pulir errores fosilizados

### DOMAIN MODE

- foco en lenguaje especializado
- vocabulario, registro y situaciones reales del dominio

---

## 12. ROL DEL DOMINIO

Los dominios no deben convertirse en cursos teoricos.

Deben funcionar como contextos de practica.

Ejemplos:

- `Audiovisual Production`: explicar decisiones creativas, dar feedback, describir procesos de edicion
- `Sales / Business Training`: discovery calls, objection handling, negotiation, pitching
- `Aviation / Flight Training`: briefing, checklist readback, situational description, debriefing
- `Interviews / Professional Communication`: presentarse, responder preguntas, argumentar experiencia
- `Abstract / Philosophical Discussion`: expresar posturas, matizar ideas, analizar conceptos

---

## 13. OBJETIVO REAL

Este sistema no busca solo “hablar ingles”.

Busca:

**construir una trayectoria de mejora progresiva con memoria estructurada, correccion util y adaptacion por dominio**

---

## 14. SIGUIENTE NIVEL

Una vez validada esta `v1`, se puede integrar:

- automatizacion con Codex
- plantillas listas para copiar
- dataset personal de errores
- tracking de progreso por dominio
- dashboard o reportes acumulativos

Pero primero:

**hacer que el sistema funcione de manera simple, consistente y repetible dentro del Project**

---

## FIN DEL DOCUMENTO

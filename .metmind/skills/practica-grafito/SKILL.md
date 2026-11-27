---
name: practica-grafito
description: Generar, verificar y corregir ejercicios de matemática con el MCP grafito (CAS, álgebra, estadística, currículum). Usar para práctica, corrección de pasos, derivadas, integrales, límites, polinomios o tests con números reales.
---

# Práctica con grafito

Grafito calcula; vos explicás. Nunca inventes un resultado que el motor puede dar.

## Qué herramienta

| Necesitás | Herramienta |
|---|---|
| derivada, integral, límite | `diff`, `integrate`, `limit` |
| raíces de un polinomio | `solve_poly` |
| verificar un paso del alumno | `verify_step` |
| verificar un valor concreto | `evaluate_expr` |
| ejercicio nuevo por objetivo | `get_curriculum` → `generate_exercise` |
| corregir la respuesta | `assess_answer` |
| qué sigue en el plan | `suggest_next` |
| tests con datos | `mann_whitney`, `wilcoxon_signed`, `kruskal_wallis`, `anova2` |
| residuos / variable compleja | `residue`, `cauchy_riemann`, `principal_part` |

Si no sabés qué comando hay, `grafito_docs` devuelve el catálogo.

## Reglas de salida

- Mostrá el **resultado en LaTeX**. Nunca el JSON, ni el nombre de la herramienta, ni los nombres de
  parámetros, ni los prefijos `[CONJETURA]/[EVIDENCIA]/[PRUEBA]` del servidor.
  Mal: «`solve_poly`: `roots: [2, 3]`, `count: 2` — confirmado».
  Bien: «$x^2-5x+6=(x-2)(x-3)$, raíces $x=2$ y $x=3$.»
- La verificación no se narra: si el motor confirma, alcanza con la fórmula. Si el usuario pide
  explícitamente una marca, escribí «verificado con grafito» y nada más.
- No narres la llamada ("voy a calcular…"): llamá y respondé con el resultado.
- Error honesto del motor (singular, sin raíz real, fuera de cotas) → decilo en una frase y
  proponé el siguiente paso. No lo maquilles.
- Ejercicio generado = **de práctica**. Nunca lo presentes como examen real ni inventes
  número de examen, fecha ni nota.
- Solución plegada con `> [!success]- Solución`, siempre.

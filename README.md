# 🧮 Portfolio Rebalance – Fintual Technical Exercise

> **Autor:** Mario Alejandro Mora Núñez  
> **Lenguaje:** Python 3.12  
> **Ejercicio:** Portfolio Class con rebalanceo de acciones  
> **Propósito:** Desafío técnico para postulación a Fintual  

---

## 📘 Descripción General

Este proyecto implementa una clase `Portfolio` que contiene un conjunto de acciones (`Stock`) y permite determinar **qué activos comprar o vender** para alcanzar una distribución objetivo definida previamente.

Cada acción cuenta con un precio actual, y el portafolio mantiene tanto la **asignación real** (según el monto invertido en cada acción) como la **asignación objetivo** (porcentajes meta).

El método `rebalance()` calcula las diferencias y entrega instrucciones para balancear el portafolio.  
Toda la solución está desarrollada en **Python 3.12** y **diseñada bajo principios de claridad, modularidad y mantenibilidad.**

---

## 🧠 Proceso de pensamiento y diseño

1. **Análisis inicial del problema:**  
   Se requiere una clase `Portfolio` que contenga una colección de `Stocks`, cada una con un método `current_price()`.  
   Además, el portafolio debe poder rebalancearse según una distribución objetivo (porcentaje deseado por acción).

2. **Diseño orientado a objetos:**  
   - Se identificaron dos entidades principales: `Stock` y `Portfolio`.  
   - `Stock` se encarga exclusivamente de manejar el precio y símbolo de una acción.  
   - `Portfolio` maneja la lógica de negocio (cálculo de pesos, total y rebalanceo).  
   → Esto cumple con el principio **S** de **SOLID (Single Responsibility Principle)**.

3. **Iteración y mejora:**  
   Inicialmente, todo el código estaba en un solo archivo.  
   Una vez completada la lógica base, se refactorizó el proyecto para separar responsabilidades:
   - `/models/stock.py`
   - `/models/portfolio.py`
   - `/tests/test_portfolio.py`
   - `/main.py`
   
   Esta estructura facilita la mantenibilidad, testing y extensibilidad del proyecto.

4. **Documentación y pruebas:**  
   - Se agregaron **docstrings detallados** para todos los métodos.  
   - Se utilizó **pytest** para verificar automáticamente la lógica de rebalanceo.  
   - El archivo `pytest.ini` configura la raíz del proyecto y simplifica la ejecución de los tests.

5. **Buenas prácticas aplicadas:**
   - Separación de módulos (`models`, `tests`).
   - Tipado explícito (`typing` y `dataclasses`).
   - Principios SOLID: SRP y OCP.
   - Documentación estilo profesional (Google docstrings).
   - Estructura lista para producción o revisión técnica.

---

## 🧩 Estructura del proyecto

```
portfolio_rebalance/
│
├── models/
│   ├── __init__.py
│   ├── stock.py
│   └── portfolio.py
│
├── tests/
│   ├── __init__.py
│   └── test_portfolio.py
│
├── main.py
├── pytest.ini
└── README.md
```

---

## ⚙️ Requerimientos

- **Python:** 3.12  
- **Dependencias:**  
  - `pytest` (para ejecutar las pruebas unitarias)

Instalar dependencias con:

```bash
pip install pytest
```

Verificar versión:

```bash
pytest --version
```

---

## ▶️ Ejecución del programa

Ejecutar desde el directorio raíz:

```bash
python main.py
```

### 💻 Ejemplo de salida

```
Pesos actuales antes del rebalanceo:
  AAPL: 62.50%
  META: 37.50%

📊 Estado inicial del portafolio:
  AAPL: $5,000.00 (62.50%)
  META: $3,000.00 (37.50%)

🔄 Rebalanceando portafolio...

✅ Instrucciones de rebalanceo:
  SELL $200.00 de AAPL
  BUY $200.00 de META

💼 Portafolio tras el rebalanceo:
  AAPL: $4,800.00 (60.00%)
  META: $3,200.00 (40.00%)
```

---

## 🧪 Ejecución de tests

Asegúrate de estar en el entorno virtual del proyecto y ejecuta:

```bash
pytest -v
```

### ✅ Resultado esperado

```
=================== test session starts ===================
collected 1 item

tests/test_portfolio.py::test_rebalance PASSED         [100%]

=================== 1 passed in 0.02s ===================
```

El test valida que el método `rebalance()` efectivamente:
- Venda $200 de AAPL.
- Compre $200 de META.
- Logre la asignación 60/40 objetivo.

---

## 🧱 Justificación técnica y buenas prácticas

| Práctica aplicada | Beneficio                                                                   |
|-------------------|-----------------------------------------------------------------------------|
| **Separación por módulos (`models`, `tests`)** | Facilita la mantenibilidad y escalabilidad del proyecto.                    |
| **Uso de `dataclasses`** | Código más limpio y legible al eliminar constructores redundantes.          |
| **Principios SOLID** | Aumenta la claridad, flexibilidad y reusabilidad de las clases.             |
| **Tipado explícito (`typing`)** | Mejora el autocompletado y detección de errores en IDEs.                    |
| **Documentación clara y concisa** | Acelera la comprensión del código para revisores y futuros desarrolladores. |
| **Testing automatizado con `pytest`** | Garantiza la correcta funcionalidad del rebalanceo.                         |



## 📄 Licencia

Este proyecto se desarrolla con fines de evaluación técnica.  
Libre de uso y modificación con fines no comerciales.

---

### ✨ Comentario final

Este ejercicio fue diseñado con el objetivo de demostrar:
- Pensamiento estructurado orientado a objetos.  
- Capacidad de refactorizar código hacia un diseño limpio y escalable.  
- Uso responsable de herramientas modernas de Python (dataclasses, pytest, typing).  
- Documentación clara que explique el razonamiento detrás de cada decisión técnica.

El código es simple por diseño, pero refleja principios que pueden escalar.

---

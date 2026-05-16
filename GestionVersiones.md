# Laboratorio 8 – Gestión de Versiones
**Ingeniería de Software II | Universidad Rafael Landívar**

---

## 1. Descripción General

Se desarrolló una aplicación de saludo interactiva ("Greeter App") en Python que permite demostrar la coexistencia de dos versiones activas en paralelo:

| Versión | Rama Git       | Comportamiento                                          |
|---------|----------------|---------------------------------------------------------|
| v1.0    | `release/v1.0` | Saludo básico en español, sin logs ni selección de idioma |
| v2.0    | `release/v2.0` | Selección de idioma (ES/EN/FR), logging con timestamp   |

---

## 2. Estrategias de Gestión de Versiones Implementadas

Se combinaron **dos estrategias** del laboratorio:

### 2.1 Ramas (Branches)

El repositorio usa el siguiente modelo de ramas:

```
master
├── release/v1.0    ← versión estable básica
├── release/v2.0    ← versión estable con mejoras (rama activa)
└── feature/multi-idioma  ← feature branch (ya integrada)
```

- `master`: rama principal, refleja el estado más reciente.
- `release/v1.0`: rama de mantenimiento de la versión 1.0.
- `release/v2.0`: rama de release activa con las nuevas funcionalidades.
- `feature/multi-idioma`: rama de característica donde se desarrolló el soporte multilingüe antes de ser integrada a master.

### 2.2 Feature Flags (Release Flags)

El archivo `config.json` actúa como tablero de control de características. Cada flag habilita o deshabilita una funcionalidad sin cambiar el código fuente de `app.py`:

```json
// release/v1.0 — config.json
{
  "version": "1.0",
  "features": {
    "language_selection": false,
    "logging": false,
    "show_timestamp": false
  }
}
```

```json
// release/v2.0 — config.json
{
  "version": "2.0",
  "features": {
    "language_selection": true,
    "logging": true,
    "show_timestamp": true
  }
}
```

El mismo `app.py` ejecuta ambas versiones: si los flags están desactivados, la aplicación se comporta como v1.0; si están activados, como v2.0.

---

## 3. Decisiones Tomadas

| Decisión | Justificación |
|----------|---------------|
| Usar un solo `app.py` compartido | Evita duplicación de código; los flags controlan el comportamiento |
| `config.json` como fuente de verdad | Permite cambiar de versión solo editando el archivo, sin tocar lógica |
| Rama `release/vX.Y` por versión | Sigue el patrón de releases estables de GitFlow, fácil de mantener |
| Rama `feature/` para nueva funcionalidad | Aísla el desarrollo del soporte multilingüe hasta estar listo |
| Logs en archivo separado (`logs/app.log`) | No contamina la salida estándar; la carpeta está en `.gitignore` |

---

## 4. Flujo de Release

```
feature/multi-idioma  →  master  →  release/v2.0
                                         ↑
                         release/v1.0 (rama de soporte paralela)
```

1. El desarrollo de nuevas características ocurre en ramas `feature/`.
2. Una vez lista, la feature se integra a `master`.
3. Se crea una rama `release/vX.Y` desde `master` como snapshot estable.
4. La rama `release/v1.0` se mantiene en paralelo para soporte o hotfixes.

---

## 5. Evidencia del Repositorio

- Historial de commits:
  - `3ac6adf` – *versión 1.0: saludo básico en español* (base de `release/v1.0`)
  - `06aa595` – *v2.0: habilitar selección de idioma, logging y timestamp*
- Ramas activas: `master`, `release/v1.0`, `release/v2.0`, `feature/multi-idioma`
- Archivo de flags: `config.json` (diferente por rama)

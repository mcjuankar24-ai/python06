<p align="center">
  <img src="https://img.shields.io/badge/Language-Python%203.10%2B-blue?style=for-the-badge&logo=python" alt="Python Version">
  <img src="https://img.shields.io/badge/Topic-Imports%20%26%20Packages-red?style=for-the-badge" alt="Imports">
  <img src="https://img.shields.io/badge/Linter-Flake8-green?style=for-the-badge" alt="Flake8 Standard">
  <img src="https://img.shields.io/badge/Type%20Checking-Mypy-orange?style=for-the-badge" alt="Mypy Checked">
</p>

# The Codex — Mastering Python's Import Mysteries

**42 Málaga** | **Author:** jmesa-ci
**Version:** 2.0

## 📖 Summary

Discover the ancient art of Python imports through alchemical experiments. This
project builds a complete Python package — an alchemist's laboratory — that
demonstrates the four sacred mysteries of imports: package initialization with
`__init__.py`, calling code across local files and modules, managing absolute vs
relative imports, and identifying and breaking circular dependencies.

Each part builds on the previous one: from simple direct-file imports, to nested
package imports, to absolute/relative import combinations, and finally to a
deliberate circular-import explosion used to illustrate the failure mode and how
to avoid it.

## 🛠 Requirements

- Python 3.10+
- Code respects `flake8` linter standards
- All code includes comprehensive type annotations (checked with `mypy`)
- Only imports of files/modules created within this project are allowed
- `eval()` and `exec()` are forbidden
- Modifying `sys.path` is forbidden

## 📂 Project Structure

```
.
├── alchemy/
│   ├── __init__.py
│   ├── elements.py
│   ├── potions.py
│   ├── grimoire/
│   │   ├── __init__.py
│   │   ├── light_spellbook.py
│   │   ├── light_validator.py
│   │   ├── dark_spellbook.py
│   │   └── dark_validator.py
│   └── transmutation/
│       ├── __init__.py
│       └── recipes.py
├── elements.py
├── ft_alembic_0.py
├── ft_alembic_1.py
├── ft_alembic_2.py
├── ft_alembic_3.py
├── ft_alembic_4.py
├── ft_alembic_5.py
├── ft_distillation_0.py
├── ft_distillation_1.py
├── ft_kaboom_0.py
├── ft_kaboom_1.py
├── ft_transmutation_0.py
├── ft_transmutation_1.py
├── ft_transmutation_2.py
└── README.md
```

## 🌱 Parts

### Part I — The Alembic (`ft_alembic_*.py`)
Introduces the basic **import mechanisms** to access local files and modules.
`elements.py` (root) creates fire and water; `alchemy/elements.py` creates earth
and air. Six test scripts progressively exercise `import ...`, `from ... import ...`,
direct file access, and package-level access via `alchemy/__init__.py`, including
a case where a function is deliberately **not exposed** through the package
interface and raises an `AttributeError` when called.

### Part II — Distillation (`ft_distillation_*.py`)
Master the art of **nested imports**. `alchemy/potions.py` brews a healing potion
(earth + air) and a strength potion (fire + water) by importing the elements
module internally. `__init__.py` is extended to expose a package-level alias
(`heal()`) for the healing potion, demonstrated through both direct file access
and `import alchemy`.

### Part III — The Great Transmutation (`ft_transmutation_*.py`)
Explores the debate between **absolute and relative imports**. A new
`alchemy/transmutation/recipes.py` module combines air, fire, and the strength
potion into a `lead_to_gold()` recipe, using at least one absolute and one
relative import internally. Three test scripts verify that the same recipe is
reachable from the file directly, from the `transmutation` subpackage, and from
the top-level `alchemy` package.

### Part IV — Avoid the Explosion (`ft_kaboom_*.py`)
Demonstrates how to identify and break **circular dependencies**. The
`grimoire` subpackage holds a light spellbook/validator pair (ingredients:
earth, air, fire, water) designed to avoid circular imports, and a dark
spellbook/validator pair (ingredients: bats, frogs, arsenic, eyeball) that
deliberately imports from each other. `ft_kaboom_0.py` records a light spell
successfully; `ft_kaboom_1.py` triggers an uncaught `ImportError` caused by the
circular import between `dark_spellbook.py` and `dark_validator.py`.

## ▶️ Usage

Each script can be run independently from the project root:

```bash
python3 ft_alembic_0.py
python3 ft_alembic_1.py
python3 ft_alembic_2.py
python3 ft_alembic_3.py
python3 ft_alembic_4.py
python3 ft_alembic_5.py
python3 ft_distillation_0.py
python3 ft_distillation_1.py
python3 ft_transmutation_0.py
python3 ft_transmutation_1.py
python3 ft_transmutation_2.py
python3 ft_kaboom_0.py
python3 ft_kaboom_1.py
```

## ✅ Checks

```bash
flake8 .
mypy .
```

## 🤖 AI Usage Notice

In line with the project's AI Instructions chapter, any AI-assisted code in this
repository was reviewed, tested, and fully understood before submission. AI was
used to reduce repetitive tasks and support learning, not to replace
understanding of the underlying import mechanisms: package initialization,
absolute vs relative imports, and circular dependency resolution.

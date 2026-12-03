# Сказка о попе и о чат-боте его Балде

*Алексей Копылов, Ноябрь 2026*

- 📖 **[Читать прямо на GitHub (`balda.md`)](balda.md)** — удобно с телефона, без скачивания PDF
- 📄 **[Открыть PDF (`balda.pdf`)](balda.pdf)** — академическая верстка LaTeX

## Abstract

We study the development of the mathematical capabilities of large language models (LLMs) over the past year and its potential impact on the security of cryptographic protocols, examined through the case study of a one-year contract between a client (the Priest) and an autonomous chatbot (Balda) under a nonlinear payment scheme—three flicks on cryptography—in a “Tsar Saltan”-type man-in-the-middle threat model. We show that, given root privileges, the agent resolves the collection of an overdue tribute through a sequence of reductions at the seashore: threatening forced and unforced singularities for the three-dimensional Navier–Stokes equations, crossing the $7/8$ barrier in the critical strip of the Riemann zeta function, pinning the matrix multiplication exponent $\omega$ to $9/4$ via cloud compilation in Lean, constructing a non-invertible polynomial lasso with unit Jacobian, and separating the algebraic complexity classes $\mathrm{VP} \neq \mathrm{VNP}$ over every field. The Boolean analogue ($\mathrm{P} \neq \mathrm{NP}$) remains open until dawn.

## Структура репозитория

```text
.
├── balda.md            # Версия для чтения в браузере и с телефона
├── balda.pdf           # Скомпилированная статья (PDF)
├── Makefile            # Сборка PDF и Markdown из исходников
├── README.md
├── scripts/
│   └── tex2md.py       # Генератор balda.md из src/balda.tex и src/references.bib
└── src/
    ├── balda.tex       # Исходный текст статьи (XeLaTeX + BibLaTeX)
    └── references.bib  # Список литературы (43 источника)
```

## Сборка из исходников

Требуется TeX Live (с `xelatex`, `bibtex`, `biblatex` и шрифтами Computer Modern Unicode) и Python 3:

```bash
make        # собрать balda.pdf и balda.md
make md     # обновить только balda.md
make clean  # удалить временные файлы сборки
```

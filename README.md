# Agent Skills

A personal collection of modular skills built on the open **Agent Skills** standard (`SKILL.md` + `references/`). Designed for progressive disclosure: agents read compact routing instructions first and load domain-specific reference files on demand.

---

## Repository Structure

```text
agent-skills/
└── pishi-sokrashchay/          # Copywriting & editing in Russian informational style
    ├── SKILL.md                # Core workflow, briefing logic, and triggers
    └── references/             # Modular rulebooks loaded on demand
        ├── 01-words.md
        ├── 02-sentences.md
        ├── 03-paragraphs-lists.md
        ├── 04-bureaucracy.md
        └── 05-structure-and-genres.md
```

## Compatibility

* **Native support:** Claude (Claude Code, Desktop, Web), Gemini Skills, Cursor, Windsurf, Cline, OpenAI Codex CLI.
* **Custom pipelines (Python / n8n / API):** Pass `SKILL.md` into the system prompt and expose `references/` via tool-calling or RAG.

---

## О репозитории

Библиотека переиспользуемых скиллов для ИИ-агентов в открытом файловом формате **Agent Skills** (`SKILL.md` + папка `references/`).

### Принцип работы
Скиллы спроектированы по принципу **прогрессивной загрузки (Progressive Disclosure)**: агент сначала считывает только компактный алгоритм действий и триггеры из `SKILL.md`, а объёмные тематические справочники из `references/` подгружает точечно — только когда они нужны под конкретную задачу. Это снижает расход токенов и удерживает фокус модели на правилах.

### Состав
* **`pishi-sokrashchay`** — редактор и копирайтер на русском языке по методологии информационного стиля («Пиши, сокращай 2025»). Включает бриф-опрос при нехватке вводных и 5 модульных справочников по работе со словами, синтаксисом, абзацами, канцеляритом и форматами текстов.

### Подключение
* **Claude Code / Cursor / CLI-агенты:** скопировать папку нужного скилла в `.claude/skills/` или `.cursor/skills/`.
* **Gemini:** импортировать или сохранить через встроенный менеджер скиллов.
* **Custom GPT / API / n8n:** передать содержимое `SKILL.md` в системный промпт, а файлы из `references/` подключить в базу знаний (Knowledge) или через tool-call чтения файлов.

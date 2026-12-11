# pishi-sokrashchay — Russian Informational Style Agent Skill

[English](#english) | [Русский](#русский)

---

## English

**`pishi-sokrashchay`** is a modular AI agent skill for writing and editing Russian texts in the **Informational Style (Инфостиль)**, based on the methodology of *"Write, Cut 2025: How to Create Strong Text"* (*«Пиши, сокращай 2025»*) by Maxim Ilyakhov and Lyudmila Sarycheva.

### Key Features

- **Smart Briefing Workflow:** Automatically detects missing context when writing from scratch and asks 3–5 targeted questions (product/event facts, target audience, reader's pain point, desired action) before generating text—preventing hallucinations and empty clichés.
- **4-Level Editing Engine:** Processes texts systematically across **Utility & Care**, **Structure & Lists**, **Sentence Cinematography**, and **Word-level Hygiene** (removing stop-words, subjective evaluations, bureaucratic jargon, and clichés).
- **Progressive Disclosure Architecture:** Keeps the core `SKILL.md` lightweight while splitting rules and *"before → after"* examples into 5 modular reference files loaded strictly on demand.

### Repository Structure

```text
pishi-sokrashchay/
├── SKILL.md                         # Core instructions, briefing logic, and self-check rules
├── README.md                        # Documentation (EN / RU)
└── references/                      # Modular rulebooks loaded on demand
    ├── 01-words.md                  # Stop-words, filler, evaluations, clichés, jargon
    ├── 02-sentences.md              # Active verbs, human actions vs. abstractions, syntax
    ├── 03-paragraphs-lists.md       # Paragraph autonomy, reader-scenario lists, rhythm
    ├── 04-bureaucracy.md            # 6 techniques to eliminate bureaucratic language
    └── 05-structure-and-genres.md   # Utility, intros/outros, and templates for 7+ formats
```

### Installation & Usage

- **Claude Code / Cursor / Windsurf / Cline:**
  Copy the `pishi-sokrashchay/` folder into your project or global skills directory (e.g., `.claude/skills/pishi-sokrashchay/` or `.cursor/skills/pishi-sokrashchay/`).
- **Gemini:**
  Save or import the skill via the Gemini Skills manager.
- **Custom GPT / OpenAI Projects:**
  Paste the contents of `SKILL.md` into **Instructions** and upload the 5 files from `references/` into **Knowledge**.
- **Custom API / Python / n8n Pipelines:**
  Pass `SKILL.md` as the system prompt and expose `references/*.md` via a file-reading tool call or RAG.

---

## Русский

**`pishi-sokrashchay`** — модульный скилл для ИИ-агентов, который пишет и редактирует тексты на русском языке в **информационном стиле** по методологии книги Максима Ильяхова и Людмилы Сарычевой *«Пиши, сокращай 2025: Как создавать сильный текст»*.

### Возможности скилла

- **Умный бриф перед генерацией:** Если исходных данных мало, скилл не выдумывает факты и не заполняет текст штампами, а задаёт 3–5 точных вопросов (о продукте/событии, читателе, его задаче и целевом действии). Если прислан готовый черновик — сразу переходит к редактуре.
- **Работа на 4 уровнях текста:** Прорабатывает текст комплексно — от полезного действия и деятельной заботы о читателе до структуры абзацев, «кинематографичности» предложений и чистки слов от стоп-слов, оценок, зауми и канцелярита.
- **Прогрессивная загрузка (Progressive Disclosure):** Основной файл `SKILL.md` содержит только компактный алгоритм и триггеры, а подробные правила и примеры «было → стало» вынесены в 5 тематических справочников в папке `references/`, которые подгружаются точечно под задачу.

### Структура репозитория

```text
pishi-sokrashchay/
├── SKILL.md                         # Основной алгоритм работы, логика брифа и чек-лист
├── README.md                        # Документация (EN / RU)
└── references/                      # Модульные справочники (подгружаются по необходимости)
    ├── 01-words.md                  # Стоп-слова, вводные, оценки, штампы и заумь
    ├── 02-sentences.md              # Глаголы действия, «кино» вместо абстракций, синтаксис
    ├── 03-paragraphs-lists.md       # Автономность абзацев, перечни от сценария читателя, ритм
    ├── 04-bureaucracy.md            # 6 приемов победы над канцеляритом и исключения
    └── 05-structure-and-genres.md   # Полезное действие, композиция и схемы 7+ жанров
```

### Подключение и использование

- **Claude Code / Cursor / Windsurf / Cline:**
  Скопируйте папку `pishi-sokrashchay/` в директорию скиллов вашего проекта или системы (например, `.claude/skills/pishi-sokrashchay/` или `.cursor/skills/pishi-sokrashchay/`).
- **Gemini:**
  Сохраните или импортируйте скилл через встроенный менеджер скиллов.
- **Custom GPT / OpenAI Projects:**
  Вставьте содержимое `SKILL.md` в поле **Instructions**, а 5 файлов из папки `references/` загрузите в базу знаний (**Knowledge**).
- **API / Python / n8n-пайплайны:**
  Передайте `SKILL.md` в системный промпт, а доступ к файлам `references/*.md` организуйте через tool-call чтения файлов или RAG.

### Примеры запросов

- *«Напиши текст для карточки кожаного картхолдера на Wildberries»* → скилл уточнит ключевые факты и сценарии использования, после чего соберёт текст.
- *«Отредактируй это объявление об отключении воды, убери канцелярит»* → скилл перестроит текст по принципам «Сначала суть, потом причина» и «Деятельная забота».
- *«Помоги составить отклик на вакансию продуктового аналитика»* → скилл подгрузит схему из `05-structure-and-genres.md` и выстроит отклик по формуле «навык + доказательство».

---

*Методология основана на книге Максима Ильяхова и Людмилы Сарычевой «Пиши, сокращай 2025».*

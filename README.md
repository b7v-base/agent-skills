# Agent Skills

[English](#english) | [Русский](#русский)

---

## English

A personal library of modular skills for AI agents built on the open **Agent Skills** standard (`SKILL.md` + `references/`).

### Architecture: Progressive Disclosure

Each skill is designed to keep the agent's context window clean and focused:
1. **Routing & Workflow (`SKILL.md`):** The agent reads only compact instructions, triggers, and briefing rules first.
2. **On-Demand Knowledge (`references/`):** Heavy rulebooks, checklists, and examples are split into modular Markdown files and loaded strictly when needed for the current task.

### Available Skills

<!-- SKILLS-LIST-EN:START -->
| Skill | Purpose | References | Status |
| :--- | :--- | :--- | :--- |
| [`ai-character-profile-architect`](./ai-character-profile-architect/) | Builds a launch-ready AI influencer persona for a given niche — name, backstory, visual identity, USP, content system, monetization, tech stack, and a 30-day launch plan. Use when the user needs an influencer character, not just a "personality description". | — | Active |
| [`pishi-sokrashchay`](./pishi-sokrashchay/) | Writes and edits any texts (posts, emails, product listings, landing pages, announcements, articles, job postings) in Russian informational style based on the methodology from "Write, Shorten 2025" by Maxim Ilyakhov and Lyudmila Sarycheva. Always use this skill when the user asks to write a text from scratch, rewrite a draft, remove fluff and bureaucratese, or craft a clear, strong informational text. | 5 files (`references/`) | Active |
<!-- SKILLS-LIST-EN:END -->

### Installation & Compatibility

* **Claude Code / Cursor / Windsurf / Cline:**
  Copy the desired skill folder into your project or global skills directory (e.g., `.claude/skills/<skill-name>/` or `.cursor/skills/<skill-name>/`).
* **Gemini:**
  Import or save the skill via the built-in Gemini Skills manager.
* **Custom GPT / OpenAI Projects:**
  Paste the contents of `SKILL.md` into **Instructions** and upload the files from `references/` into **Knowledge**.
* **Custom Pipelines (Python / n8n / API):**
  Pass `SKILL.md` into the system prompt and expose `references/*.md` via a file-reading tool call or RAG.

---

## Русский

Персональная библиотека модульных скиллов для ИИ-агентов в открытом файловом формате **Agent Skills** (`SKILL.md` + папка `references/`).

### Принцип работы: Progressive Disclosure

Скиллы спроектированы по принципу прогрессивной (ленивой) загрузки, чтобы экономить токены и удерживать фокус модели:
1. **Алгоритм и триггеры (`SKILL.md`):** Агент сначала считывает только компактную инструкцию, логику брифа и правила самопроверки.
2. **Справочники по запросу (`references/`):** Объёмные правила, шаблоны жанров и примеры вынесены в модульные файлы и подгружаются точечно — только под конкретную задачу.

### Реестр скиллов

<!-- SKILLS-LIST-RU:START -->
| Скилл | Назначение | Референсы | Статус |
| :--- | :--- | :--- | :--- |
| [`ai-character-profile-architect`](./ai-character-profile-architect/) | Создаёт готовый к запуску профиль ИИ-влиятельного лица (AI influencer persona) для заданной ниши — с именем, предысторией, визуальной идентичностью, УТП, контент-системой, монетизацией, техстеком и планом запуска. Использовать, когда нужен персонаж-инфлюенсер, а не просто «описание личности». | — | Активен |
| [`pishi-sokrashchay`](./pishi-sokrashchay/) | Пишет и редактирует любые тексты (посты, письма, карточки товаров, лендинги, объявления, статьи, вакансии) в информационном стиле по методологии книги «Пиши, сокращай 2025» Максима Ильяхова и Людмилы Сарычевой. Используй этот скилл всегда, когда пользователь просит написать текст с нуля, переписать черновик, убрать воду и канцелярит или оформить сильный информационный текст. | 5 файлов (`references/`) | Активен |
<!-- SKILLS-LIST-RU:END -->

### Подключение и совместимость

* **Claude Code / Cursor / Windsurf / Cline:**
  Скопируйте папку нужного скилла в директорию скиллов проекта или системы (например, `.claude/skills/<skill-name>/` или `.cursor/skills/<skill-name>/`).
* **Gemini:**
  Импортируйте или сохраните скилл через встроенный менеджер скиллов.
* **Custom GPT / OpenAI Projects:**
  Вставьте содержимое `SKILL.md` в поле **Instructions**, а файлы из папки `references/` загрузите в базу знаний (**Knowledge**).
* **Свои пайплайны (Python / n8n / API):**
  Передайте `SKILL.md` в системный промпт, а доступ к файлам `references/*.md` организуйте через tool-call чтения файлов или RAG.

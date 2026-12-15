# ai-character-profile-architect

[English](#english) | [Русский](#русский)

---

## English

An Agent Skill that designs a launch-ready **AI influencer persona** for a specific niche — complete with positioning, backstory, reproducible visual identity (HEX palette, capsule wardrobe, silhouette), USP, content system, monetization ladder, production tech stack, risk mitigation, and a 30-day launch plan.

Built for content teams, brand architects, and creators who need a commercially viable digital persona ready for image/video generation pipelines rather than a generic "character description."

### Key Features & Hard Rules

- **Interactive Clarification (Step 0):** Asks mandatory clarifying questions one by one (niche, USP mode, monetization mode) before generating the profile.
- **Verbatim User Inputs:** Never silently rewrites user-supplied USP or monetization models; validates them against niche criteria and lists optional improvements separately.
- **Generator-Ready Visuals:** Defines reproducible visual parameters (silhouette, asymmetry, signature object, capsule wardrobe, 3–4 HEX color codes, visual habits, and negative prompts).
- **Ethical & Legal Guardrails:** Enforces AI transparency labeling, prohibits cloning real influencers, avoids inventing sensitive personal traits (nationality, religion, trauma), and bans "easy-money" guarantees.

### 10-Step Architecture

| Step | Module | Deliverable |
| :--- | :--- | :--- |
| **0** | **Clarification** | Interactive brief: niche narrowing, `utp_mode` (`default` / `own`), `monetization_mode` (`default` / `own`). |
| **1** | **Positioning Core** | Name, 2–3 handles, one-line archetype, age/geography/languages, and content contrast. |
| **2** | **Backstory** | Year-by-year career timeline (origins, early hard lessons, turning point, current status) + 3–4 humanizing personal details. |
| **3** | **Visual Identity** | Reproducible spec table: silhouette, signature object, capsule wardrobe, HEX palette, framing habits, and anti-patterns. |
| **4** | **USP** | Formula-based or verbatim user USP with a 4-point audit and a concrete subscriber promise. |
| **5** | **Content System** | 3–4 content pillars (including evidence & failure cases), brand voice rules, and weekly cadence. |
| **6** | **Monetization** | 4–5 tier product ladder (front-end to community) or validated custom model with content entry points. |
| **7** | **Persona Tech Stack** | LoRA/Style Reference consistency rules, voice/TTS parameters, video pipeline, and QA checklist. |
| **8** | **Risks** | Risk-to-response matrix covering AI distrust, "guru" fatigue, content staleness, and disclaimers. |
| **9** | **30-Day Launch Plan** | 4-week execution roadmap with 2–3 concrete actions and a deliverable per week. |
| **10** | **Closing** | Optional next-step extensions (voice guide, first scripts, landing page template). |

### Installation & Usage

1. **Claude Code / Cursor / Windsurf / Cline:**
   Place the `ai-character-profile-architect/` folder into `.claude/skills/` or `.cursor/skills/`.
2. **Gemini:**
   Import `SKILL.md` via the Gemini Skills manager.
3. **ChatGPT / Custom GPT:**
   Paste `SKILL.md` contents into **Instructions**.

#### Example Invocation

```text
Use skill ai-character-profile-architect. Niche: finance for freelancers. Language: English. Audience: solo specialists aged 25–40.
```

---

## Русский

Скилл для ИИ-агентов, который проектирует готового к запуску **AI-инфлюенсера** под заданную нишу: от позиционирования, легенды и воспроизводимого визуального кода (HEX-палитра, капсульный гардероб, силуэт) до УТП, контент-системы, воронки монетизации, технического стека продакшена, матрицы рисков и плана запуска на 30 дней.

Предназначен для контент-команд, бренд-архитекторов и продюсеров, которым нужен коммерчески продуманный цифровой персонаж для передачи в генераторы изображений и видео, а не абстрактное «описание личности».

### Ключевые особенности и жёсткие правила

- **Пошаговый бриф (Шаг 0):** Перед генерацией поочерёдно задаёт уточняющие вопросы (ниша, режим УТП, режим монетизации) с готовыми вариантами ответа.
- **Сохранение авторских вводных:** Не переписывает молча УТП или модель монетизации пользователя — проверяет их по чек-листу и выносит рекомендации отдельным списком.
- **Воспроизводимый визуал:** Фиксирует параметры для стабильных генераций (силуэт, асимметрия, сигнатурный предмет, капсульный гардероб, 3–4 цвета с HEX-кодами, привычки в кадре и стоп-лист).
- **Прозрачность и безопасность:** Обязательно включает маркировку ИИ-персонажа в риски и план запуска, запрещает копирование реальных людей, выдумывание чувствительных фактов (национальность, религия, травмы) и обещания лёгкого заработка.

### 10 шагов проектирования (`profile.md`)

| Шаг | Блок | Результат |
| :--- | :--- | :--- |
| **0** | **Уточнение (Бриф)** | Сбор вводных по одному вопросу: ниша, `utp_mode` (`default` / `own`), `monetization_mode` (`default` / `own`). |
| **1** | **Ядро позиционирования** | Имя, 2–3 никнейма, архетип в одну строку, возраст/гео/языки и контраст (против какого контента выступает). |
| **2** | **Бэкстори** | Карьерная линия по годам (истоки, 2 этапа реального опыта, поворотный момент, текущий статус) + 3–4 личные детали. |
| **3** | **Визуальная айдентика** | Таблица для генераторов: силуэт, сигнатурный предмет, капсульный гардероб, HEX-палитра, детали кадра и чего избегать. |
| **4** | **УТП** | Сборка по формуле или аудит текста пользователя по 4 критериям + измеримое обещание подписчику. |
| **5** | **Контент-система** | 3–4 рубрики (включая кейсы с цифрами и разбор ошибок), голос бренда и частота публикаций. |
| **6** | **Монетизация** | Лестница из 4–5 продуктов (от трипвайера до комьюнити) или проверка модели пользователя с точками входа. |
| **7** | **Технический стек** | Консистентность генераций (LoRA / Style Reference / seed), параметры голоса/TTS, пайплайн видео и чек-лист качества. |
| **8** | **Риски** | Таблица «риск → реакция» (недоверие к ИИ, эффект «очередного гуру», выгорание контента, дисклеймеры). |
| **9** | **План запуска на 30 дней** | 4 недели по 2–3 конкретных действия и артефакту на каждую неделю. |
| **10** | **Финал** | Предложение расширений: гайд по голосу, сценарии первых роликов, шаблон лендинга. |

### Подключение и запуск

1. **Claude Code / Cursor / Windsurf / Cline:**
   Скопируйте папку `ai-character-profile-architect/` в директорию `.claude/skills/` или `.cursor/skills/`.
2. **Gemini:**
   Импортируйте `SKILL.md` через менеджер скиллов Gemini.
3. **ChatGPT / Custom GPT:**
   Вставьте содержимое `SKILL.md` в поле **Instructions**.

#### Пример запуска

```text
Используй навык ai-character-profile-architect. Ниша: финансы для фрилансеров. Язык: русский. Аудитория: соло-специалисты 25–40 лет.
```

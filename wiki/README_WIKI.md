# README_WIKI
## Guida alla cartella `wiki/` del progetto `LLM_WIKI_AFU`

---

## 1. Scopo della cartella `wiki/`

La cartella `wiki/` contiene la documentazione interna del progetto `LLM_WIKI_AFU`.

Questa cartella non contiene AFU di business, ma i documenti che definiscono:

- le regole di struttura del progetto
- gli standard di estrazione AFU → Markdown
- le convenzioni di naming
- le decisioni operative adottate nel tempo
- le linee guida per mantenere la qualità della knowledge base

In sintesi:

- `afu/` contiene il contenuto funzionale
- `wiki/` contiene le regole con cui quel contenuto viene costruito e mantenuto

---

## 2. Obiettivo della documentazione interna

La documentazione presente in `wiki/` serve a rendere il progetto:

- leggibile
- coerente
- mantenibile nel tempo
- indipendente dalla memoria delle singole persone
- preparato a una futura interrogazione tramite LLM

L’obiettivo non è creare documentazione teorica, ma documenti operativi che aiutino a:

- estrarre correttamente nuove AFU
- evitare inconsistenze tra file Markdown
- chiarire cosa è ammesso e cosa non lo è
- rendere il progetto evolutivo e controllabile

---

## 3. Contenuti attesi nella cartella `wiki/`

La cartella `wiki/` può contenere documenti come:

- `TEMPLATE_OPERATIVO_AFU.md`
- `README_WIKI.md`
- eventuali guide future su:
  - naming
  - versioning
  - struttura cartelle
  - regole di qualità
  - criteri di automazione futura

### Esempio di struttura

```text
LLM_WIKI_AFU/
└── wiki/
    ├── README_WIKI.md
    ├── TEMPLATE_OPERATIVO_AFU.md
    └── ...

# ARCHITETTURA_LLM_V1
## Architettura iniziale del motore LLM per `LLM_WIKI_AFU`

---

## 1. Scopo del documento

Questo documento definisce l’architettura iniziale (**V1**) della componente LLM del progetto `LLM_WIKI_AFU`.

L’obiettivo della V1 è trasformare `LLM_WIKI_AFU` da knowledge base documentale in una knowledge base **interrogabile** sui file Markdown già strutturati nel progetto.

La V1 deve consentire di:
- ingerire i file Markdown del progetto
- costruire un indice locale
- eseguire query sui contenuti
- produrre risposte automatiche grounded
- mantenere tracciabilità rispetto ai file e alle sezioni consultate

Questo documento non descrive ancora una UI finale, ma l’architettura logica e tecnica minima necessaria per arrivare alla prima interrogazione reale della wiki.

---

## 2. Riferimento concettuale

L’architettura di `LLM_WIKI_AFU` si ispira al pattern generale di **LLM Wiki**:

- fonti originali immutabili
- wiki persistente in Markdown
- schema operativo che governa struttura e workflow
- operazioni principali di ingest, query e manutenzione

Nel progetto `LLM_WIKI_AFU`, questo pattern viene **adattato** al dominio AFU e ai vincoli già definiti.

---

## 3. Adattamento al progetto `LLM_WIKI_AFU`

L’implementazione della V1 **non replica in modo letterale** il workflow del pattern generico.

In particolare:

- non usa Obsidian
- non tratta i file originali AFU come sorgente diretto del retrieval nella V1
- usa Markdown strutturati come corpus interrogabile principale
- mantiene una modalità **strict** e verificabile
- privilegia controllo, tracciabilità e auditabilità
- adotta un retrieval ibrido, non solo un indice manuale

Il progetto assume quindi una forma:

- **locale-first**
- **Markdown-first**
- **human-curated + LLM-assisted**
- **grounded by evidence**

---

## 4. Obiettivi funzionali della V1

La V1 deve supportare almeno questi scenari:

### 4.1 Query puntuali
Esempi:
- “Quali sono i filtri del report?”
- “Come viene calcolato il KPI?”
- “Quali colonne espone la versione 1.0?”

### 4.2 Query evolutive
Esempi:
- “Quando è cambiata questa funzione?”
- “In quale versione compare questa regola?”
- “La gestione di questo campo è cambiata nel tempo?”

### 4.3 Query comparative
Esempi:
- “Cosa cambia tra v1.0 e v1.1?”
- “Quali differenze ci sono tra due AFU simili?”

### 4.4 Query di tracciabilità
Esempi:
- “Da quale AFU arriva questa regola?”
- “Su quali file si basa questa risposta?”

---

## 5. Principi guida dell’architettura

La V1 deve rispettare i seguenti principi.

### 5.1 Grounded first
Le risposte devono essere basate sui file Markdown della wiki e devono esplicitare le evidenze usate.

### 5.2 Strict by design
Il sistema non deve inventare contenuti mancanti. Se il corpus non contiene una risposta certa, il sistema deve dichiararlo.

### 5.3 Local-first
La V1 deve funzionare localmente, in un progetto aperto in VS Code, senza dipendere da servizi cloud obbligatori.

### 5.4 Incrementalità
L’architettura deve consentire evoluzioni future senza imporre complessità eccessiva nella V1.

### 5.5 Separazione dei livelli
Devono restare distinti:
- il contenuto sorgente
- il contenuto Markdown strutturato
- l’indice
- la query
- la generazione della risposta

---

## 6. Livelli architetturali

La V1 è organizzata in cinque livelli logici.

### 6.1 Layer delle fonti
Contiene:
- AFU originali
- eventuali documenti sorgente futuri

Questi file restano la fonte primaria, ma non sono il retrieval primario nella V1.

### 6.2 Layer della wiki
Contiene i file Markdown strutturati:
- `AFU.md`
- `history.md`
- `versions/vX.Y.md`
- eventuali file in `releases/`, `decisions/`, `wiki/`

Questo è il corpus principale della V1.

### 6.3 Layer di ingestione
Legge la wiki Markdown, estrae contenuti e metadati, costruisce unità indicizzabili.

### 6.4 Layer di indicizzazione
Mantiene:
- indice lessicale
- indice vettoriale
- metadati filtrabili

### 6.5 Layer di query e answering
Riceve la domanda, recupera le evidenze rilevanti e genera una risposta grounded.

---

## 7. Struttura tecnica proposta

```text
LLM_WIKI_AFU/
├── afu/
├── releases/
├── decisions/
├── wiki/
└── llm/
    ├── ingest/
    ├── index/
    ├── query/
    ├── data/
    ├── config/
    └── scripts/
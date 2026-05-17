# TEMPLATE OPERATIVO AFU
## Conversione AFU cliente → Markdown per LLM_WIKI_AFU

---

## 1. Obiettivo

Questo documento definisce lo standard operativo per trasformare una AFU del cliente in un set di file Markdown all’interno del progetto `LLM_WIKI_AFU`.

L’obiettivo è:
- estrarre solo il contenuto funzionale rilevante
- ridurre il rumore documentale non utile alla consultazione
- standardizzare la struttura dei file `.md`
- rendere le AFU confrontabili nel tempo
- preparare i contenuti a una futura interrogazione tramite LLM

Questo template **non** sostituisce il documento AFU originale, che resta la fonte primaria.

---

## 2. Perimetro di analisi del documento sorgente

### 2.1 Sezioni da includere
Per ogni AFU vanno analizzate **solo** queste sezioni del template cliente:

1. **1. Scopo e Ambito**
2. **3.1 Funzionalità**
3. **5. Dettaglio Funzioni**

### 2.2 Regola di stop nel capitolo 5
Nel capitolo **5. Dettaglio Funzioni**, il contenuto va estratto **solo fino al paragrafo “Use Case” escluso**.

### 2.3 Sezioni da escludere
Tutto il contenuto da **“Use Case” in poi** deve essere ignorato.

A titolo esemplificativo, risultano esclusi:
- Use Case
- Flussi operativi
- Definizione Pagine / Schermate
- Algoritmi
- Gestione Stati della Funzionalità
- Messaggi e Notifiche
- Gestione Errori e Casi particolari
- Vincoli e dipendenze funzionali
- Allegati
- Open Points

---

## 3. Struttura standard della cartella AFU

Ogni AFU deve essere rappresentata con la seguente struttura:

```text
LLM_WIKI_AFU/
└── afu/
    └── <NOME_AFU>/
        ├── AFU.md
        ├── history.md
        └── versions/
            └── v1.0.md
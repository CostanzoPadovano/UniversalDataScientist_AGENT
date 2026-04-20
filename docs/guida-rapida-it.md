# Guida Rapida IT

Questa guida serve per usare l’agente in modo pratico, senza dover ricordare tutta l’architettura.

## 1. Cosa fa questo sistema

Questo sistema funziona come:
- analista dati generalista di default
- assistente locale con memoria persistente
- sistema specializzabile quando serve

Modalità disponibili:
- `general mode` per dataset qualsiasi
- `bioinfo mode` per task bioinformatici
- specialisti opzionali:
  - `data-qc-senior`
  - `stats-senior`
  - `bioinfo-senior`

## 2. Cosa aprire prima

Ordine consigliato:
1. avvia il modello locale
2. apri Obsidian sul vault
3. apri OpenCode nella repo

Ogni launcher aggiorna anche `opencode.json` con il profilo corretto (`35b` o `27b`) prima di avviare `llama-server`.
Considera `opencode.json` come il file di profilo attivo: quando cambi launcher viene riscritto.
I launcher sono opzionali e in genere restano locali, non parte del template versionato.

File utili:
- [opencode.example.json](../opencode.example.json)
- [AGENTS.md](../AGENTS.md)
- [wiki/index.md](../wiki/index.md)

## 3. Dove mettere i file

Usa sempre queste cartelle:
- `raw/inbox/` per materiale nuovo
- `raw/sources/` per fonti curate
- `raw/assets/` per allegati e immagini
- `reports/` per output generati
- `wiki/queries/` per risposte riusabili
- `cases/` per note di analisi reali

## 4. Uso base: dataset generico

Se hai un dataset normale, parti sempre così:

```text
Analizza questo dataset in general mode.
Ispeziona prima struttura e qualità dei dati, proponi un piano, esegui l’analisi minima utile, salva gli output in reports/ e riassumi risultati e limiti.
```

Se vuoi maggiore prudenza sulla qualità:

```text
Analizza questo dataset in general mode.
Usa data-qc-senior prima di qualsiasi modellazione se trovi ambiguità nella struttura del dataset.
```

## 5. Quando usare uno specialista

Chiama uno specialista solo quando serve davvero.

### `data-qc-senior`
Usalo per:
- dataset confusi
- colonne poco chiare
- rischio leakage
- dubbi su unità di osservazione o split

Prompt:

```text
Analizza questo dataset in general mode ma usa data-qc-senior prima di proporre il modello.
```

### `stats-senior`
Usalo per:
- scelta del test statistico
- regressioni
- survival
- interpretazione inferenziale

Prompt:

```text
Fai l’analisi, ma prima dell’interpretazione finale fai revisionare il piano statistico a stats-senior.
```

### `bioinfo-senior`
Usalo per:
- RNA-seq
- scRNA-seq
- AnnData `.h5ad`
- dati genomici
- workflow bioinformatici

Prompt:

```text
Questo task è bioinformatico. Usa bioinfo-senior e attiva bioinfo mode.
```

## 6. Quando attivare `bioinfo mode`

Attivalo solo se il task è chiaramente bioinformatico.

Esempi:
- bulk RNA-seq
- DESeq2
- edgeR
- Scanpy
- Seurat
- scATAC
- ChIP-seq
- survival in contesto biomedico

Prompt:

```text
Usa bioinfo mode.
Controlla metadati e input, proponi il workflow corretto, esegui l’analisi e verifica che output e interpretazione siano coerenti.
```

## 7. Come aggiungere una nuova fonte alla wiki

Passi:
1. metti il file in `raw/inbox/`
2. se è una fonte buona, spostalo in `raw/sources/`
3. chiedi l’ingest

Prompt:

```text
Ingesta questa fonte nella wiki.
Crea una source note, aggiorna le pagine rilevanti, aggiorna wiki/index.md e aggiungi una entry in wiki/log.md.
```

## 8. Come salvare una risposta utile

Se una risposta non deve andare persa:

```text
Se il risultato è riusabile, salvalo in wiki/queries/ e aggiorna index e log.
```

Questo è importante: altrimenti il buon lavoro resta solo nella chat.

## 9. Prompt pronti da copiare

### Analisi generica

```text
Analizza /percorso/al/dataset.csv in general mode.
Fai prima QC e schema inspection, proponi un piano minimo, esegui l’analisi, salva output in reports/run_01/ e riassumi i risultati con limiti e assunzioni.
```

### Analisi generica con review statistica

```text
Analizza /percorso/al/dataset.csv in general mode.
Scegli il metodo più adatto, ma fai controllare la parte inferenziale a stats-senior prima della conclusione finale.
```

### Analisi con controllo qualità forte

```text
Analizza /percorso/al/dataset.csv in general mode.
Prima usa data-qc-senior per controllare schema, leakage, duplicati e qualità dei dati, poi procedi con l’analisi.
```

### Task bioinformatico

```text
Usa bioinfo mode.
Analizza questi dati come task bioinformatico, usa bioinfo-senior se necessario, verifica metadati e input, esegui il workflow e salva output e log.
```

### Ingest wiki

```text
Ingesta questa fonte nella wiki.
Aggiorna source note, pagine rilevanti, wiki/index.md e wiki/log.md.
```

### Lint della wiki

```text
Fai una wiki lint pass.
Controlla pagine orfane, contraddizioni, cross-link mancanti e risultati recenti che dovrebbero essere archiviati.
```

## 10. Regola mentale giusta

Usalo così:
- generalista prima
- specialista solo quando serve
- wiki per ricordare
- reviewer per fidarti del risultato

Se parti sempre da questo schema, il sistema resta ordinato e non diventa caotico.

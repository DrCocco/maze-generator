# Generatore di Labirinti 🧩

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-linux%20%7C%20macos%20%7C%20windows-lightgrey.svg)

Applicazione TUI (Text User Interface) per generare labirinti stampabili con seed ripetibili.

## Caratteristiche

- 🎲 **Generazione deterministica**: usa un seed per creare labirinti ripetibili
- 📏 **Dimensioni personalizzabili**: da 5x5 fino a 100x100 celle
- 🎯 **Tre livelli di difficoltà**: Facile, Medio, Difficile
- 🧱 **Spessore pareti regolabile**: da 1 (sottile) a 3 (spesso)
- 📄 **Export PDF**: stampa su formato A4 o Letter
- 👁️ **Anteprima ASCII**: visualizza il labirinto nel terminale
- 🎨 **Interfaccia TUI moderna**: con scroll e controlli compatti

## Installazione

### Prerequisiti

- Python 3.8 o superiore
- pip

### Setup

```bash
cd maze-generator
pip install -r requirements.txt --break-system-packages
```

Oppure usa un virtual environment:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Utilizzo

Avvia l'applicazione:

```bash
python app.py
```

### Controlli

- **Tab**: naviga tra i campi
- **Spazio**: seleziona opzioni radio
- **Enter**: conferma input
- **G**: genera anteprima (shortcut)
- **Q**: esci dall'applicazione

### Flusso di lavoro

1. Inserisci un **seed** numerico (es: 42, 12345)
2. Imposta **larghezza** e **altezza** in celle (5-100)
3. Regola lo **spessore pareti** (1-3):
   - **1**: pareti sottili, labirinto più leggibile
   - **2**: spessore medio
   - **3**: pareti spesse, più difficile da seguire visivamente
4. Seleziona la **difficoltà**:
   - **Facile**: più percorsi alternativi (15%)
   - **Medio**: equilibrato (10%)
   - **Difficile**: pochi percorsi alternativi (5%)
5. Scegli il **formato pagina** (A4 o Letter)
6. Clicca **"Genera Anteprima"** per vedere il labirinto
7. Clicca **"Salva PDF"** per esportare il file

### Output

I PDF vengono salvati in:
```
maze-generator/output/maze_seed_[SEED].pdf
```

## Algoritmo

L'applicazione usa l'algoritmo **Recursive Backtracking** per generare labirinti perfetti (con una sola soluzione). La difficoltà viene poi modificata aggiungendo percorsi alternativi.

## Esempio

```
Seed: 42
Dimensioni: 15x15
Difficoltà: Medio
Output: maze_seed_42.pdf
```

Usando lo stesso seed otterrai sempre lo stesso labirinto!

## Struttura del progetto

```
maze-generator/
├── app.py           # TUI principale (Textual)
├── maze.py          # Logica generazione labirinto
├── pdf_export.py    # Export PDF
├── requirements.txt # Dipendenze
├── README.md        # Questa documentazione
└── output/          # Directory PDF generati
```

## Licenza

Progetto rilasciato sotto licenza MIT - vedi il file [LICENSE](LICENSE) per i dettagli.

## Contribuire

Contributi, issues e feature requests sono benvenuti! Sentiti libero di controllare la [issues page](https://github.com/TUO_USERNAME/maze-generator/issues).

## Autore

**Federico**

## Supporto

Se questo progetto ti è stato utile, metti una ⭐️ su GitHub!

## Changelog

### v1.0.0 (2026-01-29)
- Release iniziale
- Generazione labirinti con seed
- Export PDF
- TUI con Textual
- Supporto dimensioni fino a 100x100
- Controllo spessore pareti (1-3)
- 3 livelli di difficoltà

## Tips

- Per labirinti complessi usa dimensioni 50x50 o superiori
- Labirinti enormi (80x80+) richiedono più tempo per generare ma sono molto sfidanti
- Spessore 1 è ideale per labirinti grandi (migliore leggibilità)
- Spessore 2-3 funziona meglio per labirinti piccoli-medi
- Seed interessanti da provare: 42, 1337, 2024, 314159
- Per stampa ottimale su A4: larghezza ~20-25, altezza ~28-35 con spessore 1
- Il pannello sinistro ha scroll se i controlli non entrano tutti sullo schermo
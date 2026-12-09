🏠 [Indice](../../README.md)

# 📓 Quaderni Jupyter · 4CI novembre-dicembre

I quaderni interattivi che svolgiamo insieme in classe. Ogni quaderno contiene un richiamo essenziale della teoria, gli esercizi e una cella **Verifica** per controllare subito il risultato.

## 🕐 Organizzazione proposta (2 + 1)

- **2 ore consecutive di programmazione (con i portatili):** si lavora insieme sui quaderni Jupyter (e in S5 sullo script del roguelike da terminale), così basta un solo allestimento per tutta la sessione.
- **1 ora di teoria e confronto (senza portatili):** spiegazione, previsioni alla lavagna e risposte ai dubbi raccolti.

## 📚 Elenco dei quaderni

| Settimana | Quaderno | Contenuto |
| --- | --- | --- |
| S1 | [S1 - Primi passi con Python](4CI%20nov-dic%20S1%20-%20Primi%20passi%20con%20Python.ipynb) | Variabili, tipi, operatori, `input` e f-string |
| S2 | [S2 - Decisioni, cicli e funzioni](4CI%20nov-dic%20S2%20-%20Decisioni%2C%20cicli%20e%20funzioni.ipynb) | Condizioni, cicli, funzioni e `return` |
| S3 | [S3 - Liste e matrici](4CI%20nov-dic%20S3%20-%20Liste%20e%20matrici.ipynb) | Liste, slicing, aliasing e mappe 2D |
| S4 | [S4 - Dizionari](4CI%20nov-dic%20S4%20-%20Dizionari.ipynb) | Dizionari, `.get()` e dati annidati |
| S5 | [S5 - Progettare un programma](4CI%20nov-dic%20S5%20-%20Progettare%20un%20programma.ipynb) | Funzioni pure, casi limite e test per il gioco |
| Ripasso | [Esercitazione completa](4CI%20nov-dic%20-%20Esercitazione.ipynb) | Quaderno unico di ripasso su tutto il bimestre |

## 🛠️ Come si usano in VS Code

1. Apri il file `.ipynb` in VS Code (con l'estensione **Jupyter** di Microsoft).
2. In alto a destra clicca **Select Kernel** e scegli il tuo Python (se chiede `ipykernel`, accetta l'installazione).
3. Esegui le celle dall'alto in basso con **Shift + Invio**: prima la tua cella di codice, poi la cella **Verifica**.
4. Non modificare i file `assert_s*.py` e `assert_utils.py`: servono a verificare gli esercizi.
5. Per lo script terminale di **S5** (il roguelike giocabile con `blessed`), installa `blessed` una sola volta con `python -m pip install blessed` ed eseguilo nel terminale integrato di VS Code. Puoi usare il [set di caratteri ASCII, Unicode ed Emoji](../%28STU%29%204CI%20nov-dic%20-%20Set%20di%20caratteri%20per%20roguelike.md) per personalizzare mappa, nemici e barre vita.

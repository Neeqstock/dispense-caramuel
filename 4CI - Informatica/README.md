# 4CI · Informatica

## Settembre-Ottobre

### 🧭 Di che cosa parliamo

**Programmazione orientata agli oggetti**

Un programma piccolo si scrive riga dopo riga. Un programma grande, come un registro elettronico, un videogioco o l'app di una banca, ha bisogno di un'organizzazione. La **programmazione orientata agli oggetti** divide il programma in oggetti: ognuno ha i suoi dati, sa fare alcune cose e collabora con gli altri.

In questo bimestre usiamo Java, che già conosci, per costruire passo dopo passo i quattro principi della programmazione a oggetti: **incapsulamento, ereditarietà, polimorfismo e astrazione**. Da novembre ritroveremo le stesse idee in Python.

### 📅 Dispense Settembre-Ottobre

- [x] [S1 - Classi e oggetti](1%20SETT-OTT/%28STU%29%204CI%20sett-ott%20S1%20-%20Classi%20e%20oggetti.md) — Che differenza c'è tra il progetto di una cosa e la cosa vera, e come Java tiene gli oggetti in memoria.
- [x] [S2 - Costruttori e overloading](1%20SETT-OTT/%28STU%29%204CI%20sett-ott%20S2%20-%20Costruttori%20e%20overloading.md) — Come far nascere un oggetto già completo, in più modi diversi.
- [x] [S3 - Incapsulamento](1%20SETT-OTT/%28STU%29%204CI%20sett-ott%20S3%20-%20Incapsulamento.md) — Come proteggere i dati di un oggetto perché nessuno lo metta in uno stato impossibile.
- [x] [S4 - Ereditarietà](1%20SETT-OTT/%28STU%29%204CI%20sett-ott%20S4%20-%20Ereditariet%C3%A0.md) — Come una classe riusa e specializza un'altra classe, senza copiare codice.
- [x] [S5 - Polimorfismo e casting](1%20SETT-OTT/%28STU%29%204CI%20sett-ott%20S5%20-%20Polimorfismo%20e%20casting.md) — Come lo stesso comando produce risposte diverse a seconda dell'oggetto che lo riceve.
- [x] [S6 - Classi astratte e interfacce](1%20SETT-OTT/%28STU%29%204CI%20sett-ott%20S6%20-%20Classi%20astratte%20e%20interfacce.md) — Come scrivere codice che dipende da che cosa un oggetto sa fare, non da come lo fa.
- [x] [S7 - Ripasso in flashcard](1%20SETT-OTT/%28STU%29%204CI%20sett-ott%20S7%20-%20Ripasso%20in%20flashcard.md) — Quiz, flashcard e collegamenti tra tutti gli argomenti.
- **S8 - Verifica** — Mostrare che cosa hai capito: prevedere, correggere e progettare.

## Novembre-Dicembre

### 🧭 Di che cosa parliamo

**Python: ambiente e sintassi**; **Decisioni, cicli e funzioni**; **Liste e matrici**; **Dizionari**; **Progettare un programma**

Python è un linguaggio diverso da Java: si scrive con meno parentesi e meno dichiarazioni, e lo si può provare una riga alla volta. Il modo di ragionare che conosci resta lo stesso; cambia la grammatica. Settimana dopo settimana costruiamo un piccolo gioco da terminale, un **dungeon**: prima l'eroe, poi il combattimento, lo zaino e la mappa, la scheda dei mostri e infine il gioco intero, con i test che dicono quando funziona.

Partiamo da **REPL e script**, variabili e tipi, input/output, operatori, errori e traceback. Con decisioni, cicli, funzioni e moduli organizziamo il codice e usiamo il **debugger** per seguirlo una riga alla volta. Liste, copie e riferimenti, matrici e notebook Jupyter ci aiutano a gestire i dati; i dizionari associano chiavi a valori e si combinano in strutture annidate. Infine scomponiamo il gioco in parti con un approccio agile fino al prototipo roguelike con `blessed` e ne controlliamo il comportamento con **test automatici**.

<details open>
<summary>🗺️ <b>Mappa del programma di novembre-dicembre</b></summary>
<table>
  <tr>
    <td rowspan="5" valign="middle"><b>Python 4CI</b></td>
    <td valign="top"><code>╭──</code></td>
    <td valign="top"><b>S1 · Basi e tipi</b> — Variabili come frecce, <code>int/float/str/bool</code>, <code>input()</code>, operatori e lettura del traceback</td>
  </tr>
  <tr>
    <td valign="top"><code>├──</code></td>
    <td valign="top"><b>S2 · Decisioni, cicli, funzioni</b> — Blocchi per indentazione, <code>if/elif/else</code>, <code>while</code>, <code>for</code>, <code>def</code>, <code>return</code> e moduli</td>
  </tr>
  <tr>
    <td valign="top"><code>├──</code></td>
    <td valign="top"><b>S3 · Liste e matrici</b> — Sequenze indicizzate, slicing, aliasing vs copia, griglie 2D e quaderni Jupyter</td>
  </tr>
  <tr>
    <td valign="top"><code>├──</code></td>
    <td valign="top"><b>S4 · Dizionari</b> — Coppie chiave-valore, <code>.get()</code> per evitare <code>KeyError</code>, tabelle di record e dati annidati</td>
  </tr>
  <tr>
    <td valign="top"><code>╰──</code></td>
    <td valign="top"><b>S5 · Progettazione e test</b> — Funzioni pure contro I/O, <code>assert</code>, casi limite, <code>pytest</code> e roguelike agile con <code>blessed</code></td>
  </tr>
</table>
</details>

### 📅 Dispense Novembre-Dicembre

- [ ] [S1 - Primi passi con Python](2%20NOV-DIC/%28STU%29%204CI%20nov-dic%20S1%20-%20Primi%20passi%20con%20Python.md) — Come eseguire Python, variabili e tipi, input e output, operatori ed errori.
- [ ] [S2 - Decisioni, cicli e funzioni](2%20NOV-DIC/%28STU%29%204CI%20nov-dic%20S2%20-%20Decisioni%2C%20cicli%20e%20funzioni.md) — Parti da ciò che sai in Java: diagnostica i bug del dungeon e scopri che cosa cambia con blocchi, funzioni e import in Python.
- [ ] [S3 - Liste e matrici](2%20NOV-DIC/%28STU%29%204CI%20nov-dic%20S3%20-%20Liste%20e%20matrici.md) — Come tenere tante cose in fila (lo zaino) o in tabella (la mappa) con un solo nome.
- [ ] [S4 - Dizionari](2%20NOV-DIC/%28STU%29%204CI%20nov-dic%20S4%20-%20Dizionari.md) — Come trovare un dato dal suo nome invece che dalla sua posizione.
- [ ] [S5 - Progettare un programma](2%20NOV-DIC/%28STU%29%204CI%20nov-dic%20S5%20-%20Progettare%20un%20programma.md) — Come dividere un programma in pezzi, costruire un roguelike agile con `blessed` e controllare con i test che funzioni.
- [ ] [S6 - Ripasso in flashcard](2%20NOV-DIC/%28STU%29%204CI%20nov-dic%20S6%20-%20Ripasso%20in%20flashcard.md) — Flashcard, trappole e quiz su tutto il bimestre, con la lista di ciò che serve per la verifica.
- [ ] **S7 - Verifica** — Mostrare che cosa hai capito: prevedere, correggere e scrivere programmi Python.
- [SX - Extra: Ambiente, pip e pacchetti](2%20NOV-DIC/%28STU%29%204CI%20nov-dic%20SX%20-%20Extra%20-%20Ambiente%2C%20pip%20e%20pacchetti.md) — Facoltativo: libreria standard, `pip`, `venv` e installazione di librerie come `blessed`.

### ✏️ Esercizi

- [Eserciziario di Python (novembre-dicembre)](2%20NOV-DIC/%28STU%29%204CI%20nov-dic%20-%20Eserciziario.md) — Casi svolti e da provare su traceback, flusso, funzioni, liste/matrici, dizionari e progettazione.

### 📓 Quaderni Jupyter e roguelike

I quaderni interattivi che svolgiamo insieme in classe (proposta 2+1: due ore consecutive di programmazione sui portatili e un'ora di teoria senza portatili). Le istruzioni di avvio stanno nella [guida dei quaderni](2%20NOV-DIC/Jupyter/README.md).

- [ ] [Guida ai quaderni Jupyter](2%20NOV-DIC/Jupyter/README.md) — Come aprire i notebook in VS Code, selezionare il kernel ed eseguire le verifiche.
- [ ] [Quaderno S1 - Primi passi con Python](2%20NOV-DIC/Jupyter/4CI%20nov-dic%20S1%20-%20Primi%20passi%20con%20Python.ipynb) — Variabili, tipi, operatori e f-string.
- [ ] [Quaderno S2 - Decisioni, cicli e funzioni](2%20NOV-DIC/Jupyter/4CI%20nov-dic%20S2%20-%20Decisioni%2C%20cicli%20e%20funzioni.ipynb) — Condizioni, cicli e funzioni con `return`.
- [ ] [Quaderno S3 - Liste e matrici](2%20NOV-DIC/Jupyter/4CI%20nov-dic%20S3%20-%20Liste%20e%20matrici.ipynb) — Liste, copie e mappe 2D.
- [ ] [Quaderno S4 - Dizionari](2%20NOV-DIC/Jupyter/4CI%20nov-dic%20S4%20-%20Dizionari.ipynb) — Dizionari, `.get()` e dati annidati.
- [ ] [Quaderno S5 - Progettare un programma](2%20NOV-DIC/Jupyter/4CI%20nov-dic%20S5%20-%20Progettare%20un%20programma.ipynb) — Funzioni pure, casi limite e test.
- [ ] [Esercitazione completa di ripasso](2%20NOV-DIC/Jupyter/4CI%20nov-dic%20-%20Esercitazione.ipynb) — Quaderno unico su tutto il bimestre.
- [ ] [Prototipo roguelike con `blessed`](2%20NOV-DIC/Jupyter/roguelike_blessed.py) — Script da eseguire nel terminale di VS Code (`python roguelike_blessed.py`).
- [Set di caratteri ASCII, Unicode ed Emoji per il roguelike](2%20NOV-DIC/%28STU%29%204CI%20nov-dic%20-%20Set%20di%20caratteri%20per%20roguelike.md) — Tabelle di simboli pronti (`@`, `#`, `█`, `·`, `🧱`, `🧙`) e dizionari Python per disegnare mappa e barre vita.

## Integrazioni

- [Python: scope, cioè dove vive una variabile](../Integrazioni%20e%20curiosit%C3%A0/Approfondimenti%20didattici/Python%20-%20scope%20e%20regola%20LEGB.md) — Dove Python cerca un nome (regola LEGB) e come cambiarlo da dentro una funzione.

## Allenamento

- [Simulazione verifica](1%20SETT-OTT/%28STU%29%204CI%20sett-ott%20-%20Simulazione%20Verifica.md)

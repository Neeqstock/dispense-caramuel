🏠 [Indice](../README.md) · [S5 - Progettare un programma](%28STU%29%204CI%20nov-dic%20S5%20-%20Progettare%20un%20programma.md) · [Quaderni Jupyter](Jupyter/README.md)

# 🗺️ Set di caratteri ASCII, Unicode ed Emoji per il roguelike

**4CI · Novembre-Dicembre · Riferimento pratico per il progetto roguelike (`S5` e `blessed`)**

Quando costruisci un roguelike nel terminale, ogni casella della mappa è un singolo carattere di testo. Questa pagina raccoglie i set di caratteri pronti da copiare e incollare nei tuoi dizionari o nelle tue mappe Python.

---

## 1. Set ASCII classico (compatibilità 100%)

I caratteri **ASCII** (codici da 32 a 126) funzionano identici su qualunque terminale (Windows, macOS, Linux, VS Code) e hanno sempre la stessa larghezza di **1 colonna**. Sono la scelta più sicura e quella usata anche nel prototipo [roguelike_blessed.py](Jupyter/roguelike_blessed.py).

### Personaggi e creature

| Simbolo | Significato consigliato | Note |
| :---: | --- | --- |
| `@` | Eroe (giocatore) | Il simbolo storico di *Rogue* (1980) |
| `g` | Goblin / creatura piccola | Lettere minuscole per nemici comuni |
| `r` | Ragno / ratto | |
| `s` | Scheletro / serpente | |
| `o` | Orco | |
| `G` | Guardia / Golem | Lettere maiuscole per nemici più forti o boss |
| `D` | Drago | |
| `N` | Negozio / NPC alleato | |

### Mappa, stanze e terreno

| Simbolo | Significato consigliato | Note |
| :---: | --- | --- |
| `#` | Muro solido | Oppure `%` per roccia dura |
| `.` | Pavimento della stanza | |
| `,` o `:` | Corridoio / sentiero | Utile per distinguere i corridoi dalle stanze |
| `+` | Porta chiusa | |
| `/` o `'` | Porta aperta | |
| `>` | Scala in discesa (uscita / prossimo livello) | Usato in `roguelike_blessed.py` |
| `<` | Scala in salita (ritorno) | |
| `~` | Acqua / fiume / lava | |
| `^` | Trappola visibile | |
| ` ` | Vuoto / spazio non esplorato | Spazio normale |

### Oggetti e interfacce (HUD)

| Simbolo | Significato consigliato | Note |
| :---: | --- | --- |
| `!` | Pozione | In `roguelike_blessed.py` si può usare `!` o `P` |
| `?` | Pergamena | |
| `$` | Monete / tesoro | |
| `*` | Gemma / chiave speciale | |
| `/` | Bacchetta | |
| `)` | Arma (spada, arco) | |
| `[` | Armatura / scudo | |
| `%` | Cibo / razione | |
| `+ - \|` | Bordi e cornici dei menu | Es. `+------+`, `\| HP: 80 \|` |
| `= -` | Barra della vita | Es. `HP [======----] 60/100` |

---

## 2. Set Unicode (box-drawing e simboli moderni)

Nei terminali moderni UTF-8 (come il terminale integrato di VS Code, Windows Terminal, Linux e macOS) puoi usare i caratteri **Unicode** per avere muri continui, ombreggiature e barre più pulite.

### Cornici e muri continui (*Box Drawing*)

| Categoria | Caratteri pronti da copiare | Uso tipico |
| --- | --- | --- |
| **Linea singola** | `┌` `┐` `└` `┘` `─` `│` `├` `┤` `┬` `┴` `┼` | Finestre di stato, inventario, dialoghi |
| **Linea doppia** | `╔` `╗` `╚` `╝` `═` `║` `╠` `╣` `╦` `╩` `╬` | Bordo principale della mappa o titolo |
| **Linea spessa** | `┏` `┓` `┗` `┛` `━` `┃` | Riquadri evidenziati |
| **Blocchi e ombre** | `█` `▓` `▒` `░` | Muri pieni, nebbia di guerra, barre vita |

Esempio di stanza e cornice con *box drawing*:

```text
╔═══════════╗
║@··▓······>║
║·╔═╬═╗··▓··║
║·║···║··!··║
╚═══════════╝
```

### Terreno, oggetti e simboli compatti (larghezza 1)

| Simbolo | Significato consigliato | Note |
| :---: | --- | --- |
| `·` | Pavimento leggero | Molto più pulito del punto `.` |
| `•` | Oggetto piccolo / seme / proiettile | |
| `≈` | Acqua / onda | |
| `▲` `▼` | Scale o trappole direzionali | |
| `♦` `★` | Gemma / tesoro / stella | |
| `♥` `♡` | Cuore pieno / cuore vuoto (vita) | |
| `†` | Spada / altare / tomba | |
| `█` `░` | Barra vita piena/vuota | Es. `HP ██████░░░░ 60/100` |

⚠️ **Nota sulla larghezza nella griglia:** questi simboli Unicode occupano 1 colonna. Se vuoi usare le **Emoji** nella mappa (sezione 3), guarda il trucco delle 2 colonne qui sotto per non disallineare i muri.

---

## 3. Set di Emoji (per terminali moderni)

I terminali moderni (VS Code, Windows Terminal, Linux, macOS) mostrano le emoji a colori senza problemi. Sono ottime sia per i **messaggi e l'HUD**, sia per disegnare la **mappa**.

### Eroi, alleati e nemici

| Emoji | Significato consigliato |
| :---: | --- |
| `🧙` `🧝` `🥷` `🛡️` | Eroe (mago, elfo, ninja, cavaliere) |
| `👺` `🧌` `🧟` `💀` | Goblin, troll, zombie, scheletro |
| `🕷️` `🐍` `🦇` `🐺` | Ragno, serpente, pipistrello, lupo |
| `🐉` `👾` `👑` | Drago / boss finale |
| `🧑` `🏪` | Mercante / NPC |

### Mappa e ambiente

| Emoji | Significato consigliato |
| :---: | --- |
| `🧱` `🪨` `🌲` | Muro di mattoni, roccia, albero |
| `🚪` `🪜` `🕳️` | Porta, scala / uscita, botola |
| `💧` `🔥` `⚡` | Acqua, fuoco / lava, trappola |
| `⬛` `⬜` `🟩` | Casella piena (buio, muro, prato) |

### Oggetti, bottino e barra di stato (HUD)

| Emoji | Significato consigliato |
| :---: | --- |
| `🧪` `🍎` `🍖` | Pozione, mela / cibo, carne |
| `🗝️` `💰` `💎` `📜` | Chiave, monete, gemma, pergamena |
| `⚔️` `🏹` `🪄` `🛡️` | Spada, arco, bacchetta, scudo |
| `❤️` `💔` `🔋` `⭐` | Vita piena, ferita, energia, punti/livello |

### Come non disallineare la mappa con le Emoji (il trucco delle 2 colonne)

Quasi tutte le emoji sono larghe **2 colonne** di terminale, mentre `.` o `#` sono larghi **1 colonna**. Se mescoli `🧱` (largo 2) e `.` (largo 1), le righe risultano storte.

La soluzione è semplicissima: **dai 2 colonne a ogni casella** (per esempio usa due spazi `"  "` oppure `"· "` per il pavimento):

```text
🧱🧱🧱🧱🧱🧱🧱
🧱🧙    🧱  🚪🧱
🧱  🧱  🧱  🐉🧱
🧱🧪🧱      💰🧱
🧱🧱🧱🧱🧱🧱🧱
```

*(Suggerimento: se qualche emoji con simbolo composto — come `🗝️` o `⚔️` — ti appare spostata di un mezzo spazio sul tuo font, preferisci emoji singole senza variante, come `🔑`, `🗡️`, `🧪`, `🧱`, `🧙`, `🐉`.)*

---

## 4. Dizionario Python pronto da copiare

Puoi salvare i simboli in un dizionario all'inizio del programma (in questo modo cambiare stile tra ASCII, Unicode ed Emoji richiede di toccare un solo posto):

```python
SIMBOLI_ASCII = {
    "muro": "#",
    "pavimento": ".",
    "eroe": "@",
    "uscita": ">",
    "pozione": "!",
    "tesoro": "$",
    "goblin": "g",
    "ragno": "r",
}

SIMBOLI_UNICODE = {
    "muro": "█",
    "pavimento": "·",
    "eroe": "@",
    "uscita": "▼",
    "pozione": "⚗",
    "tesoro": "♦",
    "goblin": "g",
    "ragno": "r",
}

SIMBOLI_EMOJI = {
    "muro": "🧱",
    "pavimento": "  ",  # 2 spazi per restare allineato alle emoji larghe 2 colonne
    "eroe": "🧙",
    "uscita": "🚪",
    "pozione": "🧪",
    "tesoro": "💎",
    "goblin": "👺",
    "ragno": "🕷️",
}


def barra_vita(attuale, massima, lunghezza=10):
    pieni = round((attuale / massima) * lunghezza)
    vuoti = lunghezza - pieni
    return "█" * pieni + "░" * vuoti
```

---

🏠 [Indice](../README.md) · [S5 - Progettare un programma](%28STU%29%204CI%20nov-dic%20S5%20-%20Progettare%20un%20programma.md) · [Quaderni Jupyter](Jupyter/README.md)

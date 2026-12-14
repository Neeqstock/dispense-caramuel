# Markmap: tutorial

## Che cos'è Markdown e dove lo troviamo

**Markdown** è un modo semplice di formattare un testo usando pochi simboli: per esempio `# Titolo` crea un titolo e `**importante**` scrive **importante** in grassetto. Il testo resta leggibile anche senza un programma speciale e si può salvare in un file `.md`.

Lo troviamo, per esempio, nei file README dei progetti su **GitHub** e negli appunti di **Obsidian**. Anche chat come **WhatsApp** e **Telegram** usano alcune convenzioni simili a Markdown per formattare i messaggi, ma ne supportano solo una parte e con regole che possono essere diverse.

Molti assistenti basati sull'**intelligenza artificiale** usano Markdown nelle risposte: l'interfaccia lo trasforma in titoli, elenchi, grassetto e blocchi di codice.

Per provarlo senza creare una mappa, apri [StackEdit](https://stackedit.io/): scrivi in Markdown e osserva l'anteprima del testo formattato.

Con Markmap scrivi un elenco di testo e ottieni una mappa mentale. Non devi installare niente né registrarti.

Sul sito, sotto gli esempi completi, trovi anche le mappe interattive: puoi spostarle, ingrandirle e aprire i rami. Il testo resta copiabile anche se le mappe non si caricano.

## Aprire l'editor

1. Apri il browser e vai su [markmap.js.org/editor](https://markmap.js.org/editor).
2. Scrivi (o incolla) il testo nell'area di scrittura.
3. Guarda la mappa: si aggiorna mentre scrivi.

## La prima mappa

La regola è una: **i titoli e le voci di elenco diventano rami**. Copia questo testo nell'editor:

```markdown
# Il computer

## Hardware

- CPU
- Memoria
    - RAM
    - Disco

## Software

- Sistema operativo
- Applicazioni
```

| Scrivi | Ottieni |
| --- | --- |
| `#` e uno spazio | Il centro della mappa |
| `##` e uno spazio | Un ramo principale |
| `###` e uno spazio | Un ramo più piccolo |
| `-` e uno spazio | Una voce dentro il ramo |
| Spazi davanti a `-` | Una voce dentro la voce sopra |

Si chiama **struttura ad albero**: da un punto di partenza si diramano rami, che si diramano ancora. Le cartelle del computer funzionano allo stesso modo.

## Abbellire le voci

Questi simboli funzionano dentro qualsiasi ramo.

| Scrivi | Ottieni |
| --- | --- |
| `**importante**` | Grassetto |
| `*termine*` | Corsivo |
| `~~sbagliato~~` | Testo barrato |
| `==da ricordare==` | Testo evidenziato |
| `` `codice` `` | Stile da codice |
| `[testo](https://indirizzo)` | Un link cliccabile |
| `- [x] fatto` e `- [ ] da fare` | Caselle di spunta |
| `![descrizione](https://indirizzo-immagine)` | Un'immagine presa dal web |

L'HTML (per esempio `<br>`) viene ignorato: non usarlo per andare a capo. Fa eccezione il tag `<img>`, che serve per scegliere la grandezza di un'immagine.

## Testi lunghi

In un ramo metti poche parole. Per le spiegazioni hai due strumenti.

**A capo automatico.** Aggiungi queste righe in cima a tutto il testo: i rami più larghi del valore indicato vanno a capo da soli.

```markdown
---
markmap:
  wrapWidth: 250
---
```

**Note.** Un paragrafo normale, senza `#` né `-`, diventa un pallino accanto al ramo. Cliccalo per leggere il testo.

```markdown
# Il computer

## CPU

È il componente che esegue le istruzioni dei programmi.

## RAM

Memoria veloce che si svuota quando spegni il computer.
```

Le note non compaiono nelle immagini esportate: si vede solo il pallino.

## Cambiare l'aspetto

Le impostazioni stanno in cima al testo, tra due righe di `---`. Gli spazi davanti alle opzioni contano.

```markdown
---
markmap:
  layout: two-sided
  theme: cards
  wrapWidth: 250
  foldLevel: 2
---
```

| Opzione | Cosa fa | Valori |
| --- | --- | --- |
| `layout` | Disposizione dei rami | `tree` (a destra), `two-sided` (ai due lati), `org-chart` (dall'alto in basso) |
| `theme` | Stile grafico | `classic`, `cards`, `minimal` |
| `colorScheme` | Sfondo chiaro o scuro | `light`, `dark`, `auto` |
| `wrapWidth` | Larghezza dopo cui si va a capo (pixel) | un numero; `0` disattiva |
| `foldLevel` | Livello da cui i rami partono chiusi | un numero |

Per chiudere all'apertura un solo ramo, aggiungi alla fine della sua riga `<!-- markmap: fold -->`.

Dettagli nella documentazione: [opzioni](https://markmap.js.org/docs/guide/options), [temi e disposizioni](https://markmap.js.org/docs/guide/themes-and-layouts), [commenti speciali](https://markmap.js.org/docs/guide/magic-comments).

## Salvare, portare a casa, consegnare

Fai queste tre cose **quando hai finito**, prima di chiudere il browser.

1. **Link:** usa la funzione di condivisione (Share) dell'editor e copia l'indirizzo. Il link contiene la mappa: mandatelo per aprirla a casa.
2. **Copia di sicurezza:** copia tutto il testo in un file e salvalo con il nome `mappa.md`.
3. **Consegna:** se serve un'immagine, esporta in PNG o SVG.

Se cambi la mappa, copia un link nuovo: quello vecchio contiene la versione di prima. Chi riceve il link vede tutto il contenuto, quindi non scrivere dati personali.

## Se qualcosa non funziona

| Problema | Controlla |
| --- | --- |
| Un titolo non diventa un ramo | C'è uno spazio dopo `#`? |
| Una voce è al livello sbagliato | Gli spazi davanti a `-` sono allineati? |
| Il testo è diventato un pallino | Manca il `-` davanti: ora è una nota |
| Le impostazioni non funzionano | Sono in cima, tra due `---`, con i nomi scritti esattamente? |
| `<br>` o `maxWidth` non fanno nulla | Sono della vecchia versione: usa `wrapWidth` |

## Come fare una mappa mentale su un argomento

Una mappa mentale è un disegno delle tue idee. Al centro c'è l'argomento, e intorno le cose che lo riguardano, collegate tra loro. Serve per capire e per ricordare.

1. **Scegli l'argomento** e mettilo al centro. Per esempio: *Internet*.
2. **Butta giù tutte le parole che ti vengono in mente**, senza ordine: sito, Wi-Fi, password, video, router, truffe.
3. **Fai dei gruppi.** Metti insieme le parole che si somigliano e dai un nome a ogni gruppo. Questi nomi sono i rami principali.
4. **Sistema ogni parola** nel suo ramo, dalla più generale alla più precisa.
5. **Controlla.** Manca qualcosa? Una parola starebbe meglio in un altro ramo?

Ecco come potrebbe venire:

```markdown
# Internet

## Per collegarsi

- Router
- Wi-Fi

## Cosa faccio

- Siti
- Video

## Sicurezza

- Password
- Truffe
```

Tre consigli:

- Usa **poche parole** per ogni ramo, non frasi intere.
- Per ogni collegamento chiediti: *questa cosa fa parte di quella sopra?*
- Non esiste una sola mappa giusta. La tua può essere diversa da quella di un compagno.

## Alcuni esempi

Copia un esempio nell'editor, guarda la mappa e prova a cambiarlo.

**Gli animali**

```markdown
# Animali

## Mammiferi

- Cane
- Gatto
- Delfino

## Uccelli

- Aquila
- Pinguino

## Pesci

- Squalo
- Trota
```

**La pizza**

```markdown
# Pizza

## Impasto

- Farina
- Acqua
- Lievito
- Sale

## Condimento

- Pomodoro
- Mozzarella

## Cottura

- Forno molto caldo
- Pochi minuti
```

**Il mio smartphone**

```markdown
# Smartphone

## Parti che tocco

- Schermo
- Tasti
- Fotocamera

## Parti dentro

- Processore
    - Fa i calcoli
- Memoria
    - Conserva foto e app
- Batteria
    - Dà energia

## Programmi

- Sistema operativo
- App
    - Messaggi
    - Giochi
```

**L'esempio completo: Linux**

Qui ci sono quasi tutti i trucchi insieme: immagine, grassetto, colori, link, caselle, formule, un ramo chiuso e i pallini con il testo dentro. Copialo tutto, anche le prime righe.

````markdown
---
markmap:
  layout: two-sided
  theme: cards
  wrapWidth: 250
---

# Linux

## La mascotte

- <img src="https://upload.wikimedia.org/wikipedia/commons/3/35/Tux.svg" width="60" height="71" alt="Il pinguino Tux">
- Si chiama **Tux**

## Che cos'è

Un sistema operativo è il programma che fa funzionare il computer. Gli altri programmi si appoggiano a lui.

- Un ==sistema operativo==
- È *software libero*: si può usare, studiare, modificare e condividere
- Creato da [Linus Torvalds](https://it.wikipedia.org/wiki/Linus_Torvalds) nel `1991`

## Dove si trova

- Server
- Telefoni Android
- Computer di casa <!-- markmap: fold -->
    - Ubuntu
    - Linux Mint
    - Debian

## Comandi

- `ls`

  Mostra i file di una cartella.

- `cd`

  Ti sposta in un'altra cartella. Per esempio:

  ```bash
  cd Documenti
  ```

## Da fare

- [x] Leggere la mappa
- [ ] Provare un comando

## Numeri

- Un byte ha 8 bit
- Può avere $2^8 = 256$ valori
````

- I **pallini** si aprono con un clic: ce n'è uno su "Che cos'è" e uno su ogni comando.
- "Computer di casa" parte **chiuso**: clicca il cerchietto per aprirlo.

<link rel="stylesheet" href="../../assets/css/markmap-tutorial.css">
<script src="../../assets/js/markmap-tutorial.js" defer></script>

⬅️ [S3 - Dal relè alle porte](%28STU%29%201CI%20nov-dic%20S3%20-%20Dal%20rel%C3%A8%20alle%20porte.md) · 🏠 [Indice](../README.md) · [S5 - XOR e la somma](%28STU%29%201CI%20nov-dic%20S5%20-%20XOR%20e%20la%20somma.md) ➡️

# 🧱 NAND

**1CI · Novembre-Dicembre · S4 · Teoria**
⏱️ **Tempo di studio: circa 20 minuti per i soli ✅** · 🔍 altri 10 · 🤓 facoltativo · nessun compito a casa obbligatorio.

>**Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo, per curiosi · 📜 storia · 🧪 esempio · ✏️ da fare · ⚠️ errore comune · 🎮 gioco · 🛠️ strumento · 🎬 video · 💭 da pensare · 🚪 uscita · 🃏 flashcard: rispondi a voce, poi apri per controllare

<img src="Allegati/1ci-nov-dic-s4-nand-mappa-html-1.svg" alt="Mappa mentale: NAND" width="100%">

## 📜 Un solo pezzo

Hai mai costruito qualcosa con i mattoncini? Con tanti pezzi di forme diverse, certo. Ma immagina un gioco in cui ti dessero **un solo tipo di mattoncino**, uguale per tutti, e ti dicessero: con questo costruisci qualunque cosa. Una casa, un'astronave, un computer.

Nei computer succede davvero. Un chip moderno contiene miliardi di interruttori elettronici (i transistor), ma i progettisti non ragionano su un interruttore alla volta: ragionano su **porte logiche**, cioè i piccoli circuiti NOT, AND e OR che hai visto in S3. E, fra tutte le porte, ce n'è una speciale: se hai a disposizione **abbastanza copie di quella porta**, puoi costruire con lei tutte le altre. Questa porta si chiama **NAND**.

In S3 hai visto tre porte: NOT, AND, OR. Ora la domanda è: servivano proprio tutte e tre? In questa dispensa scopriamo che no: basta la NAND, e vedremo passo per passo come si fa.

🎮 **In classe giochiamo a Nandgame:** partiamo dai relè e saliamo, livello dopo livello, tutti insieme.

## 🔄 La porta NAND

### ✅ L'AND con il risultato capovolto

**NAND** vuol dire «NOT AND» (*not and*): la porta NAND calcola prima un AND dei suoi ingressi e poi capovolge il risultato, cioè trasforma 0 in 1 e 1 in 0.

🧪 **Prevedi prima di leggere.** Un AND dà 1 solo con A = 1 e B = 1. Se capovolgiamo il suo risultato, in quale caso varrà 0 la NAND? Scrivi un'ipotesi.

| A | B | A AND B | A NAND B |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | **0** |

*Didascalia: la NAND vale 1 quasi sempre. Dà 0 solo quando tutti e due gli ingressi valgono 1.*

Nei disegni la NAND è un AND con un **pallino** sull'uscita. Il pallino è il segno che la porta capovolge il risultato dell'AND.

<img src="Allegati/nand-simbolo.svg" width="240" alt="Simbolo di una porta NAND: forma a D con due ingressi A e B a sinistra, un pallino sull'uscita Q a destra">

*Didascalia: il simbolo della NAND. A e B sono gli ingressi, Q l'uscita; il pallino finale capovolge il risultato dell'AND.*

<details>
<summary>🃏 <b>Che cosa fa una NAND?</b></summary>
Calcola un AND e poi capovolge il risultato.
</details>
<details>
<summary>🃏 <b>Quando vale 0 una NAND?</b></summary>
Solo quando tutti gli ingressi sono 1.
</details>
<details>
<summary>🃏 <b>Che cosa indica il pallino sull'uscita di una porta?</b></summary>
Che il risultato viene capovolto, cioè passa per un NOT.
</details>

## 🧰 Costruire con sole NAND

### ✅ NOT: basta unire gli ingressi

**Il problema.** Hai soltanto porte NAND e ti serve un NOT. Che cosa fai? Colleghi **lo stesso segnale A a tutti e due gli ingressi** della NAND: così la porta calcola `A NAND A`. Perché funziona? Quando i due ingressi sono uguali, l'AND di A con sé stesso vale proprio A (0 AND 0 = 0 e 1 AND 1 = 1). La NAND poi capovolge quel risultato, quindi l'uscita è l'opposto di A.

| A | A NAND A |
| --- | --- |
| 0 | 1 |
| 1 | 0 |

*Didascalia: con i due ingressi uguali l'AND vale A, e la NAND lo capovolge.*

```text
 A ──┬──┐
     │  ├─[ NAND ]── NOT A
     └──┘
```

Hai fatto un NOT con **una** NAND.

### ✅ AND: NAND, poi NOT

**Il problema.** Ora ti serve un AND, ma hai solo NAND. Una NAND è un AND già capovolto. Se capovolgi di nuovo il suo risultato, due capovolgimenti si annullano e torni all'AND. Quindi usi due NAND:

1. La prima NAND riceve A e B e calcola `A NAND B`.
2. La seconda NAND funziona da NOT: riceve l'uscita della prima su tutti e due gli ingressi e la capovolge.

```text
 A ──┐
     ├─[ NAND ]──┬──┐
 B ──┘           │  ├─[ NAND ]── A AND B
                 └──┘
```

Controlliamo con la tabella, passo per passo:

| A | B | A NAND B (uscita della prima) | uscita della seconda (la capovolge) | A AND B |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 |

*Didascalia: le ultime due colonne sono uguali, quindi le due NAND insieme si comportano come un AND.*

Hai fatto un AND con **due** NAND.

<details>
<summary>🃏 <b>Come si fa un NOT con una NAND?</b></summary>
Si collega lo stesso segnale a tutti e due gli ingressi: A NAND A vale NOT A.
</details>
<details>
<summary>🃏 <b>Come si fa un AND con sole NAND?</b></summary>
Con due NAND: la prima calcola A NAND B, la seconda riceve quel risultato su tutti e due gli ingressi e lo capovolge.
</details>

✏️ **Prova a mano (2 min).** Nel circuito dell'AND, prendi A = 1 e B = 1. Segui il segnale: quanto vale l'uscita della prima NAND? E quanto vale l'uscita della seconda?
<details>
<summary>🃏 <b>Soluzione</b></summary>
La prima NAND riceve 1 e 1: l'AND farebbe 1 e la NAND lo capovolge, quindi l'uscita è 0. La seconda NAND riceve quello 0 su tutti e due gli ingressi: 0 NAND 0 vale 1, perché con ingressi 0 l'AND vale 0 e la NAND lo capovolge. L'uscita finale è 1, che è proprio 1 AND 1.
</details>

### 🔍 OR: il circuito meno ovvio

**Il problema.** Come si fa un OR con sole NAND? Qui l'idea non è evidente, quindi ragioniamo con un esempio. Immagina di dover decidere se prendere l'ombrello: lo prendi se **piove** (A) **oppure** se **minaccia pioggia** (B). Questo è un OR. Dire «prendo l'ombrello» equivale a dire «**non** è vero che il tempo è bello su tutti e due i fronti», cioè non è vero che *non* piove **e** *non* minaccia pioggia. In termini di circuiti: A OR B è vero quando **non** è vero che A e B sono entrambi falsi.

Questa frase ci dice quali porte mettere:

1. **Capovolgi A e capovolgi B.** Servono due NOT, ciascuno fatto con una NAND (con gli ingressi uniti, come hai visto sopra). Dopo questo passo, un ingresso falso diventa 1.
2. **Metti i due risultati in una NAND.** La NAND dà 0 solo quando tutti e due i suoi ingressi valgono 1, cioè solo quando NOT A e NOT B valgono 1, cioè solo quando A e B valgono 0. In tutti gli altri casi dà 1: proprio come l'OR.

```text
 A ──[ NAND con ingressi uniti = NOT ]──┐
                                         ├─[ NAND ]── A OR B
 B ──[ NAND con ingressi uniti = NOT ]──┘
```

Controlliamo riga per riga:

| A | B | NOT A | NOT B | NAND dei due | A OR B |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 1 |
| 1 | 1 | 0 | 0 | 1 | 1 |

*Didascalia: la colonna «NAND dei due» coincide con la tabella dell'OR, riga per riga.*

Hai fatto un OR con **tre** NAND.

<iframe src="Allegati/s4-nand-costruzioni.html" title="NAND interattive: costruisci NOT, AND e OR e segui i valori sui fili" width="100%" height="480" style="border:0;max-width:640px" loading="lazy"></iframe>

🎮 **Prova:** [apri le NAND interattive](https://neeqstock.github.io/dispense-caramuel/1CI%20-%20Informatica/2%20NOV-DIC/Allegati/s4-nand-costruzioni.html), scegli NOT, AND o OR, cambia gli ingressi e segui i valori sui fili da una NAND all'altra.

*Didascalia: un solo tipo di porta, collegato in modi diversi, realizza NOT, AND e OR. Schema originale per questa dispensa.*

<details>
<summary>🃏 <b>Quante NAND servono per NOT, AND e OR?</b></summary>
Una per il NOT, due per l'AND, tre per l'OR.
</details>
<details>
<summary>🃏 <b>Come ragioni per costruire un OR con le NAND?</b></summary>
A OR B è vero se non è vero che A e B sono entrambi falsi: si capovolgono gli ingressi e si combinano con una NAND.
</details>

## 🌐 Una porta per tutte

### ✅ Un solo tipo di porta basta

Finora hai costruito NOT, AND e OR usando solo NAND. Ora facciamo il passo successivo. Ogni circuito che abbiamo visto in S3 è fatto con porte NOT, AND e OR collegate fra loro. Se sostituisci ogni NOT con la sua NAND, ogni AND con le sue due NAND e ogni OR con le sue tre NAND, ottieni un circuito che si comporta allo stesso modo ma usa **solo NAND**. <u>Quindi ogni circuito fatto con NOT, AND e OR si può rifare con sole NAND.</u> Per questo si dice che la NAND è una **porta universale**: da sola, in abbastanza copie, basta a costruire tutto.

🔍 **Perché usare un solo tipo di porta?** Fabbricare milioni di copie dello stesso pezzo è più semplice che fabbricare pezzi diversi. Per questo la NAND è molto usata nei chip, anche se non è l'unica porta che si usa.

### 🔍 Un errore tipico: NAND non è «NOT A AND NOT B»

Leggendo «not and» si è tentati di capovolgere A e B **prima** di fare l'AND. Ma l'ordine giusto è un altro: la NAND fa **prima l'AND, poi il NOT**. Per smascherare l'errore confronta le due tabelle sulla riga A = 0 e B = 1. La NAND vale 1, perché l'AND di 0 e 1 vale 0 e viene capovolto. Invece `NOT A AND NOT B` vale 0, perché NOT A è 1 ma NOT B è 0, e l'AND di 1 e 0 vale 0.

<details>
<summary>🃏 <b>Che cosa vuol dire che una porta è universale?</b></summary>
Che da sola, in abbastanza copie, basta a costruire tutte le altre porte.
</details>
<details>
<summary>🃏 <b>NAND vuol dire NOT A AND NOT B?</b></summary>
No: prima si fa l'AND di A e B, poi si capovolge il risultato.
</details>

## 🎮 Nandgame

Il docente proietta [Nandgame](https://nandgame.com/) e giochiamo insieme i primi livelli: si parte dai relè, e ogni livello usa i pezzi costruiti nei livelli precedenti. Qui vedi l'idea più importante dell'informatica: <u>quando hai costruito un pezzo e hai controllato che funziona, lo chiudi in una scatola e da quel momento lo usi senza pensare a come è fatto dentro.</u> Per esempio, dopo aver costruito un AND con due NAND, nei livelli successivi usi «un AND» e non ti preoccupi più delle due NAND. È la stessa astrazione di S1.

🛠️ **Come si gioca.** Prima di collegare i pezzi, scrivi a mano la tabella che il livello ti chiede. Poi costruisci il circuito: il gioco ti dice se hai ragione.

## 💭 Un pezzo solo

Se un intero computer si costruisce con un solo tipo di pezzo, che cosa lo rende «speciale»? Non il pezzo, che è sempre lo stesso. La differenza sta in **quanti** pezzi usi e in **come li colleghi**. Succede anche con la scrittura: le lettere dell'alfabeto sono poche, ma combinandole in modi diversi si scrivono libri infiniti. 💭 Secondo te, dove sta l'idea: nel mattone o nel progetto?

## 🤓 Per curiosi

### 🤓 Sheffer e la NAND

La NAND porta il nome del logico americano Henry Sheffer, che all'inizio del Novecento dimostrò che una sola operazione logica (un «connettivo», cioè una parola come «e» oppure «o» che unisce due affermazioni) basta per esprimere tutte le altre. Nei libri di logica la NAND si scrive con una barra verticale, il «tratto di Sheffer». Pare che qualcuno ci fosse arrivato prima, ma senza pubblicarlo: il filosofo Charles Peirce, a fine Ottocento.

### 🤓 La NOR, la sorella

Anche la **NOR** («NOT OR») è universale. La NOR calcola prima un OR e poi lo capovolge, quindi vale 1 solo quando tutti gli ingressi valgono 0. Con le NOR si può ricostruire tutto, proprio come con le NAND, ma con collegamenti diversi.

### 🤓 Il computer dell'Apollo

Il computer che guidò le missioni Apollo verso la Luna (nella versione chiamata Block II) era costruito con circuiti integrati che contenevano porte **NOR**: un solo tipo di mattone, ripetuto moltissime volte.

<img src="Allegati/agc-nor2.jpg" width="420" alt="Primo piano di un chip logico del computer di guida Apollo, con fili di collegamento visibili">

*Didascalia: un chip logico NOR dell'Apollo Guidance Computer. Foto storica, non uno schema del circuito.*

## ✏️ Metti alla prova

1. **Tabella a mano (✅, 2 min).** Scrivi la tabella di verità di una NAND con tre ingressi A, B, C (otto righe). In quante righe l'uscita vale 0?
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   L'AND a tre ingressi vale 1 solo con A = B = C = 1, e la NAND lo capovolge. Quindi l'uscita vale 0 in una sola riga (111) e vale 1 nelle altre sette.
   </details>
2. **Disegna (✅, 3 min).** Disegna un NOT e un AND usando soltanto NAND. Quante NAND servono in tutto?
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Il NOT è una NAND con i due ingressi collegati allo stesso segnale. L'AND sono due NAND: la prima riceve A e B, la seconda riceve l'uscita della prima su tutti e due gli ingressi. In tutto servono 1 + 2 = 3 NAND (se NOT e AND sono due circuiti separati).
   </details>
3. **Trova l'errore (✅, 2 min).** Un compagno dice: «La NAND dà 1 solo quando tutti gli ingressi sono 1.» Trova una riga della tabella che lo smentisce.
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   La riga con A = 0 e B = 0: la NAND vale 1 anche se gli ingressi sono 0. Anzi, quando tutti gli ingressi sono 1 la NAND vale 0. Il compagno ha descritto l'AND.
   </details>
4. **Completa il circuito (🔍, 4 min).** Questo circuito dovrebbe fare un OR con tre NAND, ma manca un pezzo: `NAND( NAND(A,A), ... )`. Che cosa va al posto dei puntini? Verifica con la tabella.
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Al posto dei puntini va `NAND(B,B)`, cioè NOT B. Il circuito completo è `NAND( NAND(A,A), NAND(B,B) )`: capovolge A, capovolge B e li mette in una NAND. La tabella coincide con quella dell'OR: 00→0, 01→1, 10→1, 11→1.
   </details>
5. **Che cosa fa? (🔍, 5 min).** Un circuito ha tre NAND: `X = NAND(A,B)`, `Y = NAND(A,A)` e `Z = NAND(X,Y)`. Compila la tabella con le quattro combinazioni di A e B. Quale funzione semplice riconosci in Z?
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Le righe AB danno (X, Y, Z): 00→(1, 1, 0); 01→(1, 1, 0); 10→(1, 0, 1); 11→(0, 0, 1). La colonna Z è uguale alla colonna A in tutte le righe: il circuito ricopia A e ignora B. La funzione che riconosci è semplicemente «A».
   </details>
6. **La NOR (🤓, facoltativo, 5 min).** Come si costruisce un NOT con una sola NOR? Prova con la tabella.
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Come per la NAND, si collega lo stesso segnale A a tutti e due gli ingressi: `A NOR A`. Se A = 0 la NOR riceve 0 e 0, l'OR vale 0 e viene capovolto: l'uscita è 1. Se A = 1 l'OR vale 1 e viene capovolto: l'uscita è 0. Quindi `A NOR A` vale NOT A.
   </details>

**🚪 Uscita.** Rispondi con tre azioni: 1) completa la tabella di una NAND a due ingressi; 2) disegna un NOT con una sola NAND; 3) dimmi con quante NAND si costruisce un AND.

## 🔗 Dove andiamo

Nella [S3](%28STU%29%201CI%20nov-dic%20S3%20-%20Dal%20rel%C3%A8%20alle%20porte.md) hai visto come un interruttore può prendere una decisione. Qui hai visto che per costruire tutte le decisioni bastano pezzi tutti uguali. Nella prossima dispensa un circuito imparerà una cosa che sembra tutta umana: **sommare**.

## 📚 Fonti e risorse

- [Nandgame](https://nandgame.com/): il gioco proiettato in classe. A casa, solo se vuoi.
- [NAND gate as Universal Gate](https://www.youtube.com/watch?v=cNFgilYDxuA) · ALL ABOUT ELECTRONICS, **13 min 55 s**, in inglese: osserva come si costruiscono le porte di base con le NAND.
- [NAND gate (Wikipedia, in inglese)](https://en.wikipedia.org/wiki/NAND_gate): tabella e usi della NAND. Guarda soprattutto la parte sulle porte universali.
- [Sheffer stroke (Wikipedia, in inglese)](https://en.wikipedia.org/wiki/Sheffer_stroke): la NAND vista dalla logica. Leggi solo l'introduzione.
- [Apollo Guidance Computer (Wikipedia, in inglese)](https://en.wikipedia.org/wiki/Apollo_Guidance_Computer): il computer delle missioni lunari. Guarda la foto del chip con due porte NOR.
- **Crediti immagine:** «NAND ANSI Labelled», di Inductiveload, pubblico dominio, da [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:NAND_ANSI_Labelled.svg).
- **Crediti immagine:** «AGC NOR gate», di Grabert, pubblico dominio, da [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Agc_nor2.jpg).

---

⬅️ [S3 - Dal relè alle porte](%28STU%29%201CI%20nov-dic%20S3%20-%20Dal%20rel%C3%A8%20alle%20porte.md) · 🏠 [Indice](../README.md) · [S5 - XOR e la somma](%28STU%29%201CI%20nov-dic%20S5%20-%20XOR%20e%20la%20somma.md) ➡️

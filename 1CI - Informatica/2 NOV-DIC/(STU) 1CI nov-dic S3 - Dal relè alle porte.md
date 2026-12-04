⬅️ [S2 - Il boot](%28STU%29%201CI%20nov-dic%20S2%20-%20Il%20boot.md) · 🏠 [Indice](../README.md) · [S4 - NAND](%28STU%29%201CI%20nov-dic%20S4%20-%20NAND.md) ➡️

# 💡 Dal relè alle porte

**1CI · Novembre-Dicembre · S3 · Teoria**
⏱️ **Tempo di studio: circa 20 minuti per i soli ✅** · 🔍 altri 10 · 🤓 facoltativo · nessun compito a casa obbligatorio.

>**Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo, per curiosi · 📜 storia · 🧪 esempio · ✏️ da fare · ⚠️ errore comune · 🎮 gioco · 🛠️ strumento · 🎬 video · 💭 da pensare · 🚪 uscita · 🃏 flashcard: rispondi a voce, poi apri per controllare

<img src="Allegati/1ci-nov-dic-s3-dal-rele-alle-porte-mappa-html-1.svg" alt="Mappa mentale: Dal relè alle porte" width="100%">

## 📜 Sotto il chip, un interruttore

Nella S2 la staffetta del boot partiva da un piccolo chip. Quel chip contiene dei circuiti, e ogni circuito è fatto di **interruttori**: più in basso di così non si può scendere. Un interruttore però può essere solo aperto o chiuso. Allora la domanda diventa: come può un oggetto così semplice **prendere una decisione**, per esempio «accendi la luce solo se succedono due cose insieme»?

La risposta ha una lunga storia. Per più di duemila anni la logica, cioè l'arte di ragionare bene, è stata fatta solo di parole. Aristotele scrive le regole per ragionare bene, per esempio il sillogismo: *tutti gli uomini sono mortali, Socrate è un uomo, quindi Socrate è mortale*. Per secoli i filosofi discutono su quali frasi siano vere. Poi, nel Seicento, Leibniz sogna una lingua speciale: quando due persone non sono d'accordo, invece di litigare prendono carta e penna e **calcolano** chi ha ragione.

Il sogno si avvera a metà Ottocento. Nel 1847 George Boole, un maestro inglese di umili origini che ha studiato quasi tutto da solo, scrive la logica come **algebra**: usa dei simboli al posto delle frasi, e ogni simbolo può avere solo due valori, vero o falso. Nel 1854 pubblica il libro che chiama *Le leggi del pensiero*. Non può immaginare che le sue regole, un giorno, funzioneranno dentro un telefono che sta in una tasca.

Nel 1937 un ventunenne, Claude Shannon, studente al MIT (un'università americana), scrive una tesi che collega i due mondi. Shannon dimostra che i circuiti fatti con i **relè**, molto usati nelle centrali telefoniche di allora, possono eseguire i calcoli di Boole. Quella tesi è spesso citata come una delle più influenti mai scritte.

<img src="Allegati/bell-relay-computer.png" width="420" alt="Una stanza con alte file di armadi grigi allineati in corridoi, e una persona che lavora davanti a uno di essi">

*Didascalia: la sala dei relè di un computer costruito dai Bell Laboratories per l'esercito americano, negli anni Quaranta. Gli armadi sono pieni di relè.*

🎮 **In classe facciamo un circuito umano:** voi siete interruttori, io la lampadina.

## 🔌 Il relè

### ✅ Un interruttore comandato da un altro interruttore

Un **interruttore** apre o chiude un circuito, e di solito lo muovi tu con la mano. Un **relè** è un interruttore che non muovi con la mano: lo muove la corrente di un altro circuito. Dentro il relè c'è una bobina, cioè un filo avvolto tante volte. Quando una corrente attraversa la bobina, la bobina diventa un elettromagnete (una calamita che funziona solo con la corrente) e tira una lamella di metallo. Muovendosi, la lamella chiude o apre un secondo circuito.

<img src="../1%20SETT-OTT/Allegati/relay-real.webp" width="420" alt="Relè elettromagnetico aperto: a sinistra la bobina di filo di rame, a destra le lamelle con i contatti">

*Un relè reale, senza involucro: la bobina di rame è a sinistra; le lamelle con i contatti sono a destra.*

<u>Quindi una corrente piccola, nel primo circuito, può comandare un secondo circuito diverso.</u> Nelle centrali telefoniche e nei primi computer ce n'erano a migliaia. (Sì, è un interruttore che comanda un altro interruttore. Come i sogni dentro i sogni di *Inception*, ma con più clic.)

Un relè ha due parti importanti: un ingresso e un'uscita.

- **Bobina:** è l'ingresso. Se la bobina riceve corrente, diciamo che vale 1; se non riceve corrente, vale 0. Quando la bobina non riceve corrente, il relè è **a riposo**.
- **Contatto:** è l'uscita, cioè la parte che apre o chiude il secondo circuito. Un contatto **normalmente aperto (NO)** è aperto a riposo e si chiude quando la bobina riceve corrente. Un contatto **normalmente chiuso (NC)** è chiuso a riposo e si apre quando la bobina riceve corrente.

<iframe src="Allegati/s3-rele.html" title="Relè interattivo: dai corrente alla bobina e guarda la lamella spostarsi da NC a NO" width="100%" height="400" style="border:0;max-width:640px" loading="lazy"></iframe>

🎮 **Prova:** [apri il relè interattivo](https://neeqstock.github.io/dispense-caramuel/1CI%20-%20Informatica/2%20NOV-DIC/Allegati/s3-rele.html), premi il pulsante e guarda quale lampada si accende.

*Didascalia: «Normalmente» descrive lo stato a riposo, cioè con bobina non alimentata. A riposo il contatto comune COM tocca NC; quando la bobina è alimentata, la lamella si sposta e COM tocca NO. Schema originale per questa dispensa.*

<details>
<summary>🃏 <b>Che cos'è un relè?</b></summary>
Un interruttore che si muove da solo: una piccola corrente in una bobina chiude o apre un altro circuito.
</details>
<details>
<summary>🃏 <b>Che differenza c'è fra contatto aperto a riposo e chiuso a riposo?</b></summary>
Aperto a riposo si chiude quando la bobina riceve corrente; chiuso a riposo si apre quando la riceve.
</details>

### 🔍 Relè e porta non sono la stessa cosa

Il **relè** è un oggetto fisico: lo puoi toccare, ed è uno dei pezzi con cui si costruisce un circuito. La **porta logica** invece è il *compito* che un circuito svolge, per esempio «accendi la lampadina solo se tutti e due gli interruttori sono chiusi». Per costruire una porta puoi usare relè, transistor (gli interruttori elettronici dei chip moderni) o altri componenti. Il compito svolto è lo stesso; cambia solo il componente. Come in S1, stiamo separando *che cosa fa* una cosa da *come è fatta dentro*: questa idea si chiama astrazione.

<details>
<summary>🃏 <b>Il relè e la porta logica sono la stessa cosa?</b></summary>
No: il relè è un mattone fisico; la porta è la funzione realizzata, con relè o con altri componenti.
</details>

## 🔀 Decisioni con gli interruttori

<iframe src="Allegati/s3-serie-parallelo.html" title="Circuiti interattivi: interruttori in serie (AND), in parallelo (OR) e relè chiuso a riposo (NOT), con tabella di verità" width="100%" height="440" style="border:0;max-width:640px" loading="lazy"></iframe>

🎮 **Prova:** [apri i circuiti interattivi](https://neeqstock.github.io/dispense-caramuel/1CI%20-%20Informatica/2%20NOV-DIC/Allegati/s3-serie-parallelo.html), cambia A e B e cerca da solo quando la lampadina si accende. Poi controlla la riga evidenziata nella tabella.

*Didascalia: AND richiede due contatti chiusi in serie; OR funziona con almeno un contatto chiuso in parallelo. Schema originale per questa dispensa.*

### ✅ In serie: AND

**Il problema.** Una lampadina deve accendersi **solo se** due interruttori, A e B, sono entrambi chiusi. Come li colleghi? Li metti **in serie**: uno dopo l'altro sullo stesso filo, così la corrente deve attraversarli tutti e due per arrivare alla lampadina. Se ne manca anche uno solo (cioè è aperto), il filo è interrotto e la corrente si ferma.

<u>Due interruttori in serie accendono la lampadina solo quando A e B sono tutti e due chiusi.</u> Questa decisione si chiama **AND** («e»).

### ✅ In parallelo: OR

Ora la lampadina deve accendersi se **almeno uno** dei due interruttori è chiuso. Per questo metti i due interruttori su **due strade separate**, che poi si ricongiungono prima della lampadina. La corrente può passare per la strada di A oppure per la strada di B. Basta che **una** delle due strade sia chiusa e la lampadina si accende.

<u>Due interruttori in parallelo accendono la lampadina quando almeno uno dei due è chiuso.</u> Questa decisione si chiama **OR** («o»).

### ✅ Capovolgere: NOT

Ora vogliamo il contrario: la lampadina deve essere accesa quando A **non** è attivo. Per capovolgere una risposta usiamo un relè con il contatto **chiuso a riposo** (NC) e colleghiamo la lampadina a quel contatto. L'ingresso A è la corrente della bobina.

- Se la bobina non riceve corrente (A = 0), il contatto è chiuso e la lampadina è accesa.
- Se la bobina riceve corrente (A = 1), il contatto si apre e la lampadina si spegne.

<u>Il relè con il contatto chiuso a riposo dà l'uscita opposta all'ingresso.</u> Questa decisione si chiama **NOT** («non»).

🧪 **Modello semplificato.** Immagina un dispositivo in cui il Wi-Fi si attiva solo se la modalità aereo non è attiva. In questo esempio inventato, «Wi-Fi attivo» è il NOT di «modalità aereo attiva»: quando la modalità aereo è attiva, il Wi-Fi è spento, e viceversa. I telefoni reali possono comportarsi diversamente.

<details>
<summary>🃏 <b>Con quale collegamento si ottiene un AND?</b></summary>
Con interruttori in serie: la corrente passa solo se tutti sono chiusi.
</details>
<details>
<summary>🃏 <b>Con quale collegamento si ottiene un OR?</b></summary>
Con interruttori in parallelo: basta che uno sia chiuso.
</details>
<details>
<summary>🃏 <b>Quale relè serve per fare un NOT?</b></summary>
Uno con il contatto chiuso a riposo, che si apre quando la bobina riceve corrente.
</details>

✏️ **Immagina (2 min).** Hai tre interruttori in serie e una lampadina: in quali casi la lampadina si accende? E se i tre interruttori sono in parallelo? Rispondi a un compagno senza disegnare, poi controllate insieme disegnando.
<details>
<summary>🃏 <b>Soluzione</b></summary>
In serie la corrente deve attraversare tutti e tre gli interruttori: la lampadina si accende solo se sono tutti e tre chiusi (è un AND a tre ingressi). In parallelo la corrente può scegliere fra tre strade: la lampadina si accende se almeno uno dei tre è chiuso (è un OR a tre ingressi). Per controllare, disegna le tre strade e prova a chiudere un interruttore alla volta.
</details>

## 📋 Tabelle di verità

### ✅ Falso è 0 e vero è 1

Ogni ingresso e ogni uscita di un circuito possono avere solo due stati. Scriviamo **0** quando non passa corrente (e diciamo **falso**) e **1** quando passa corrente (e diciamo **vero**). È lo stesso bit di settembre-ottobre. Una **tabella di verità** è una tabella che elenca tutte le combinazioni possibili degli ingressi e, per ognuna, scrive il valore dell'uscita. Con la tabella puoi controllare il comportamento di un circuito in ogni caso, anche in quelli che non avevi pensato.

🧪 **Prevedi prima di leggere.** Per un AND con due interruttori, quante righe avrà la tabella? Scrivi un numero.

Con 2 ingressi ci sono 4 righe. Infatti il primo ingresso può essere 0 o 1 (2 scelte) e, per ciascuna, anche il secondo può essere 0 o 1 (2 scelte): 2 × 2 = 4. Con N ingressi le righe sono 2<sup>N</sup>, cioè 2 moltiplicato per sé stesso N volte. È la stessa potenza di 2 che hai visto in S3 di settembre-ottobre. Per non dimenticare nessuna riga, le scriviamo **in ordine di conteggio binario**, cioè contando da 0 come fa un computer: 00, 01, 10, 11.

| A | B | NOT A | A AND B | A OR B |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 0 | 1 |
| 1 | 1 | 0 | 1 | 1 |

*Didascalia: le tre tabelle di base. NOT guarda solo A. AND vale 1 solo se A e B valgono entrambi 1. OR vale 0 solo se A e B valgono entrambi 0.*

⚠️ **Errore comune.** In italiano «o» a volte significa «una cosa o l'altra, ma non tutte e due» (per esempio «vuoi il gelato o la torta?»). L'**OR** dei circuiti è diverso: vale 1 anche quando A e B valgono 1 tutti e due.

<details>
<summary>🃏 <b>Quante righe ha la tabella di verità con 3 ingressi?</b></summary>
Otto, perché 2 · 2 · 2 = 2<sup>3</sup> = 8.
</details>
<details>
<summary>🃏 <b>Quando è 1 un AND?</b></summary>
Solo quando tutti gli ingressi sono 1.
</details>
<details>
<summary>🃏 <b>Quando è 0 un OR?</b></summary>
Solo quando tutti gli ingressi sono 0.
</details>

### 🔍 Tre ingressi

Con tre ingressi A, B e C le righe sono otto, sempre in ordine di conteggio binario: 000, 001, 010, 011, 100, 101, 110, 111. Per controllare di non aver dimenticato nessuna riga, conta: devono essere otto. Anche una porta può avere tre ingressi: per esempio, un AND a tre ingressi vale 1 solo quando A, B e C valgono tutti 1.

✏️ **Completa (3 min).** Scrivi la tabella di verità di `(A AND B) OR C`, con tutte le otto righe. Quante righe hanno uscita 1?
<details>
<summary>🃏 <b>Soluzione</b></summary>
Per ogni riga calcola prima A AND B, poi fai l'OR con C. Le righe ABC sono: 000→0, 001→1, 010→0, 011→1, 100→0, 101→1, 110→1, 111→1. Le righe con uscita 1 sono cinque. Per controllare: se C = 1 l'uscita è sempre 1 (quattro righe); se C = 0 l'uscita è 1 solo quando A e B valgono 1 (una riga).
</details>

## 🧩 Notazione: nomi, simboli e scatole

### ✅ Tre modi di scrivere la stessa cosa

Lo stesso concetto si scrive in modi diversi, a seconda di chi lo usa. Se a matematica hai già incontrato questi simboli, ritrovali qui: sono le stesse tre operazioni.

| Nome    | Con le parole | Simbolo di matematica | Quando è 1         |
| ------- | ------------- | --------------------- | ------------------ |
| **NOT** | non A         | ¬A                    | A è 0              |
| **AND** | A e B         | A ∧ B                 | tutti e due sono 1 |
| **OR**  | A o B         | A ∨ B                 | almeno uno è 1     |

*Didascalia: gli stessi tre concetti con i nomi dell'informatica e con i simboli della matematica.*

Chi progetta circuiti disegna ogni funzione come una **porta**: una scatola con uno o più ingressi a sinistra e **un'uscita** a destra. Che cosa ci sia dentro la scatola non importa a chi disegna il circuito: può essere fatta con relè, con transistor o con altro. Per questo AND, OR e NOT si chiamano **porte logiche**.

```text
 A ──┐
     ├─[ AND ]── uscita
 B ──┘
```

<details>
<summary>🃏 <b>Quali sono i simboli di NOT, AND e OR in matematica?</b></summary>
NOT è ¬, AND è ∧, OR è ∨.
</details>
<details>
<summary>🃏 <b>Che cos'è una porta logica?</b></summary>
Una scatola con uno o più ingressi e un'uscita, che calcola una funzione come NOT, AND o OR.
</details>

### 🔍 Precedenza: chi si calcola per primo

Se una frase contiene più operazioni, bisogna decidere quale calcolare per prima. La regola è: si calcola **prima NOT, poi AND, poi OR**. Le parentesi cambiano questo ordine: si calcola sempre prima quello che sta dentro le parentesi. Esempio: `A OR B AND C` significa `A OR (B AND C)`, perché l'AND si calcola prima dell'OR. Se invece vuoi fare prima l'OR, devi scrivere `(A OR B) AND C`. Succede lo stesso in aritmetica, dove la moltiplicazione si calcola prima dell'addizione.

<details>
<summary>🃏 <b>In quale ordine si calcolano NOT, AND e OR?</b></summary>
Prima NOT, poi AND, poi OR; le parentesi cambiano l'ordine.
</details>

## 🏗️ Circuiti composti

### ✅ Da una frase a un circuito

Una decisione reale di solito dipende da più condizioni. Per trasformarla in un circuito segui tre passi:

1. **Dai un nome a ogni condizione**, usando una lettera.
2. **Riscrivi la frase** sostituendo le parole della decisione con NOT, AND e OR.
3. **Disegna il circuito**: per ogni NOT, AND o OR che hai scritto metti una porta.

🧪 **Esempio svolto.** La frase è: «Il Wi-Fi si accende se la modalità aereo **non** è attiva **e** il router risponde.» Chiamiamo A la condizione «la modalità aereo è attiva» e R la condizione «il router risponde». La frase diventa `NOT A AND R`. Ci sono due parole logiche, quindi servono due porte: un NOT, che capovolge A, e un AND, che riceve il risultato del NOT e anche R.

```text
 A ──[ NOT ]──┐
              ├─[ AND ]── Wi-Fi
 R ───────────┘
```

| A | R | NOT A | Wi-Fi (NOT A AND R) |
| --- | --- | --- | --- |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 |

*Didascalia: il Wi-Fi funziona solo con aereo spento e router acceso (A = 0 e R = 1). È l'unica riga con uscita 1.*

<details>
<summary>🃏 <b>Quali sono i tre passi per passare da una frase a un circuito?</b></summary>
Dare un nome a ogni condizione, scrivere la frase con NOT, AND e OR, disegnare una porta per ogni NOT, AND e OR.
</details>

### 🔍 Porte collegate in sequenza

Nell'esempio l'uscita del NOT diventa l'ingresso dell'AND: una porta passa il suo risultato alla porta successiva. <u>Collegando l'uscita di una porta all'ingresso di un'altra puoi costruire qualunque circuito, anche partendo da pochissimi tipi di porta.</u> Nelle prossime settimane vedremo quanto pochi.

✏️ **Traduci (3 min).** La frase è: «Suona l'allarme se la porta o la finestra è aperta, e l'allarme è inserito.» Dai un nome alle tre condizioni e scrivi la frase con NOT, AND e OR. Servono parentesi? Perché?
<details>
<summary>🃏 <b>Soluzione</b></summary>
Chiamiamo P «la porta è aperta», F «la finestra è aperta» e I «l'allarme è inserito». La frase diventa `(P OR F) AND I`. Le parentesi servono. Senza parentesi, `P OR F AND I` significherebbe `P OR (F AND I)`, perché l'AND si calcola prima dell'OR: l'allarme suonerebbe con la porta aperta anche se non fosse inserito, e questo è sbagliato.
</details>

## 🎮 Nandgame

Il docente proietta [Nandgame](https://nandgame.com/), un gioco gratuito nel browser: parte dai relè e costruisce, livello dopo livello, tutti i pezzi di un computer. In classe giochiamo insieme i primi livelli. 🛠️ **Prima di aprire un livello, prevedi** che cosa dovrà fare il circuito e scrivi a mano la sua tabella di verità. Poi costruisci il circuito nel gioco: il gioco serve a **controllare** la tua idea, non a pensare al posto tuo.

## 💭 Un paradosso per pensare

Immagina questa frase: «**Questa frase è falsa.**» È vera o è falsa? Proviamo. Se fosse vera, direbbe la verità, e la frase dice di essere falsa: quindi sarebbe falsa. Se invece fosse falsa, direbbe una cosa sbagliata, cioè che è falsa mentre non lo è: quindi sarebbe vera. Qualunque risposta scegli, arrivi alla risposta opposta. La frase non può essere né 0 né 1, perciò non possiamo dare un valore di verità a una frase così. Si chiama **paradosso del mentitore** ed è noto da più di duemila anni. Un circuito, invece, dà sempre una sola uscita, 0 oppure 1. 💭 Una macchina potrebbe risolvere un paradosso? Tu che cosa risponderesti?

## 🤓 Per curiosi

### 🤓 Boole e i circuiti

Boole non progettava circuiti: studiava le regole del pensiero. Quasi un secolo dopo, Shannon si accorge che l'algebra di Boole descrive perfettamente anche i circuiti di interruttori: due interruttori in serie fanno un AND, due interruttori in parallelo fanno un OR. Da quel momento chi progetta circuiti usa l'algebra di Boole come linguaggio comune.

### 🤓 I computer a relè

Negli anni Quaranta alcuni grandi calcolatori erano fatti proprio di relè, come quello della foto. Facevano clic-clac a ogni calcolo. Una storia celebre, resa popolare da Grace Hopper, racconta che intorno al 1947, nel calcolatore a relè Harvard Mark II, i tecnici trovarono una falena incastrata in un relè e la incollarono sul quaderno di registro con la scritta «primo caso reale di bug trovato». La parola *bug* («insetto») per indicare un guasto era però già in uso: l'aneddoto è famoso perché è divertente, non perché sia l'origine del termine.

## ✏️ Metti alla prova

1. **Serie o parallelo? (✅, 3 min).** Per ciascuna frase scrivi se servono due interruttori in serie o in parallelo, e quale porta rappresenta.
   - La stanza è in funzione se qualcuno ha la chiave oppure conosce il codice.
   - Il motorino parte solo se la cintura è allacciata e il freno è premuto.
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Prima frase: basta una delle due condizioni, quindi due interruttori in parallelo, cioè un OR. Seconda frase: servono tutte e due le condizioni insieme, quindi due interruttori in serie, cioè un AND.
   </details>
2. **Tabella a mano (✅, 3 min).** Scrivi la tabella di verità di `NOT B AND A` con due ingressi, riga per riga. In quante righe l'uscita vale 1?
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Per ogni riga calcola prima NOT B, poi fai l'AND con A. Le righe AB sono: 00→0, 01→0, 10→1, 11→0. L'uscita vale 1 in una sola riga, quella con A = 1 e B = 0: è l'unica in cui A vale 1 e NOT B vale 1.
   </details>
3. **Trova l'errore (✅, 3 min).** Un compagno dice: «L'OR dà 1 solo quando uno degli ingressi è 1 e l'altro è 0.» Trova una riga della tabella che lo smentisce.
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   La riga con A = 1 e B = 1: l'OR vale 1 anche se gli ingressi sono tutti e due 1. Il compagno ha confuso l'OR con il «o» del linguaggio comune, che esclude il caso in cui valgono entrambi.
   </details>
4. **Circuito a due porte (🔍, 5 min).** Disegna un circuito con ingressi A, B e C che dia 1 solo quando C è 1 e almeno uno fra A e B è 1. Poi compila la tabella di verità a 8 righe.
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   La frase è `C AND (A OR B)`. Disegna prima una porta OR con ingressi A e B, poi una porta AND che riceve l'uscita dell'OR e C. Le righe ABC sono: 000→0, 001→0, 010→0, 011→1, 100→0, 101→1, 110→0, 111→1. L'uscita vale 1 in tre righe, e in ognuna C vale 1 e almeno uno fra A e B vale 1.
   </details>
5. **Quale lampadina? (🔍, 3 min).** Due lampadine sono comandate da A e B: la prima è `A AND B`, la seconda `A OR B`. Per A = 1 e B = 0, quale delle due è accesa? E con A = 0 e B = 0?
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Con A = 1 e B = 0: l'AND vale 0 (serve che entrambi valgano 1), l'OR vale 1 (basta uno). Si accende solo la seconda lampadina. Con A = 0 e B = 0: tutti gli ingressi valgono 0, quindi sia l'AND sia l'OR valgono 0 e nessuna lampadina è accesa.
   </details>
6. **Il relè non è la porta (🤓, facoltativo, 5 min).** Spiega con parole tue perché un circuito che realizza un AND può essere fatto con relè oppure con altri componenti. Riesci a pensare a un altro modo per fare un AND?
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   L'AND è definito dalla sua tabella di verità (vale 1 solo se tutti gli ingressi valgono 1), non dal pezzo con cui è costruito. Qualunque componente che si comporti così realizza un AND. Esempi: due interruttori in serie, due transistor in serie, due relè in serie, oppure (come vedremo) delle porte NAND collegate in modo opportuno.
   </details>

**🚪 Uscita.** Rispondi con tre azioni: 1) disegna due interruttori che accendano la lampadina solo se sono tutti e due chiusi; 2) scrivi la tabella di verità di un OR a due ingressi; 3) dimmi quante righe ha la tabella con quattro ingressi.

## 🔣 Come si disegnano le porte

Finora abbiamo disegnato interruttori e relè. Nei manuali e nei progetti, invece, i circuiti si disegnano con **simboli standard**: ogni porta ha la sua forma, e i fili entrano da sinistra ed escono a destra.

<img src="Allegati/simboli-porte.svg" alt="Simboli delle porte NOT (triangolo con cerchietto), AND (lato destro tondo) e OR (lato sinistro incavato e punta a destra), con le scritture NOT A, A AND B e A OR B" width="100%">

*Didascalia: i simboli più usati (stile ANSI) e le scritture che già conosci. Il cerchietto vuol dire «capovolgi»: lo ritroverai nella NAND. Schema originale per questa dispensa.*

## 👀 Un assaggio: come possono diventare

Con poche porte si fanno già cose utili. Il circuito a sinistra ne usa **cinque** e somma tre bit: lo costruiremo noi nelle prossime dispense. Ripetendo e collegando porte di questo tipo si arriva ai circuiti dei processori. Non devi capire il disegno a destra: serve solo a vedere dove porta l'idea.

<img src="Allegati/circuito-teaser.svg" alt="A sinistra un circuito di cinque porte, due XOR, due AND e un OR, che somma tre bit; a destra una fitta rete di porte ripetute che rappresenta un processore" width="100%">

*Didascalia: a sinistra un sommatore reale di cinque porte; a destra una rappresentazione stilizzata, non un vero processore, di quante porte servono in un chip moderno. Schema originale per questa dispensa.*

## 🔗 Dove andiamo

Nella [S2](%28STU%29%201CI%20nov-dic%20S2%20-%20Il%20boot.md) la staffetta partiva da un chip. Ora sai di che cosa è fatto il chip: di tante piccole decisioni, ognuna con due sole risposte, 0 o 1. Nella prossima dispensa scopriamo che **una sola porta basta** per costruire tutte le altre. Poi un circuito imparerà a **sommare**.

## 📚 Fonti e risorse

- [Nandgame](https://nandgame.com/): il gioco proiettato in classe; si parte dai relè e si costruisce un computer. Provalo a casa se hai voglia, nessun obbligo.
- [Relay computer ep. 1 - Basic logic gates](https://www.youtube.com/watch?v=F__TroRudww) · Clickety Clack, **11 min 16 s**, in inglese: guarda come i relè realizzano le prime porte logiche.
- [Logica booleana (Wikipedia)](https://it.wikipedia.org/wiki/Logica_booleana): storia di Boole. Leggi solo l'inizio.
- [A Symbolic Analysis of Relay and Switching Circuits (Wikipedia, in inglese)](https://en.wikipedia.org/wiki/A_Symbolic_Analysis_of_Relay_and_Switching_Circuits): la tesi di Shannon. Leggi la prima frase.
- **Crediti immagine:** «Bell Relay Computer», fotografia dell'esercito degli Stati Uniti, pubblico dominio, da [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Bell_Relay_Computer.png).

---

⬅️ [S2 - Il boot](%28STU%29%201CI%20nov-dic%20S2%20-%20Il%20boot.md) · 🏠 [Indice](../README.md) · [S4 - NAND](%28STU%29%201CI%20nov-dic%20S4%20-%20NAND.md) ➡️
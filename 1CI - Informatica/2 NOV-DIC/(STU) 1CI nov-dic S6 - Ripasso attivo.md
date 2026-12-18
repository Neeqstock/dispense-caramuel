⬅️ [S5 - XOR e la somma](%28STU%29%201CI%20nov-dic%20S5%20-%20XOR%20e%20la%20somma.md) · 🏠 [Indice](../README.md) · S7 - Verifica e recupero ➡️

# 🧠 Ripasso attivo

**1CI · Novembre-Dicembre · S6 · Ripasso**
⏱️ **Tempo di studio: circa 20 minuti in classe, più 15 minuti per l'assaggio di Flowgorithm** · a casa solo se vuoi: **3 giri da 10 minuti** in giorni diversi · nessun compito a casa obbligatorio.

>**Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo, per curiosi · 🧠 da ricordare · 🧪 esempio · ✏️ da fare · ⚠️ errore comune · 🎮 gioco · 🛠️ strumento · 🎬 video · 💭 da pensare · 🚪 uscita · 🃏 flashcard: rispondi a voce, poi apri per controllare

<img src="Allegati/1ci-nov-dic-s6-ripasso-attivo-mappa-html-1.svg" alt="Mappa mentale: Ripasso del bimestre" width="100%">

## 🧠 Ripassare bene

### ✅ Chiudi il quaderno, poi prova

Rileggere il quaderno dà una bella sensazione: pensi «questa cosa la so». Ma spesso è un'illusione. **Riconoscere** una risposta che hai davanti è facile; **ricordarla** da solo, senza guardarla, è più difficile. Il ripasso che funziona meglio è quindi questo: chiudi il quaderno, prova a dire o a scrivere la risposta, e solo dopo controlla sul quaderno.

🧠 <u>Prima prova a ricordare da solo, poi controlla la risposta sul quaderno.</u> Anche un tentativo sbagliato aiuta: quando poi leggi la risposta giusta, la noti di più e la ricordi meglio.

### ✅ Il semaforo

Il semaforo è un modo per scoprire che cosa devi ripassare. Per ogni riga della tabella qui sotto scegli un colore: **🟢** se lo sai spiegare a un compagno, **🟡** se lo sai più o meno, **🔴** se non lo sai ancora. Poi ripassa soltanto le righe rosse e gialle: è più veloce che rifare tutto.

| Argomento | Che cosa sai fare |
| --- | --- |
| Sistema operativo | Dire in una frase che cos'è e nominare i suoi quattro lavori. |
| Processi | Spiegare la differenza fra programma e processo, e che cosa decide lo scheduler. |
| Kernel | Dire che cos'è e perché non è il sistema operativo intero. |
| Boot | Ordinare i cinque passaggi e dire a che cosa serve il firmware. |
| RAM e disco | Dire che cosa si perde e che cosa resta dopo uno spegnimento. |
| Relè e porte | Disegnare serie e parallelo e dire quale porta realizzano. |
| Tabelle di verità | Scrivere le righe in ordine, anche per tre ingressi. |
| NAND | Costruire un NOT e un AND con sole NAND. |
| Somma | Sommare due bit scrivendo somma e riporto, e dire quali porte servono. |

### 🔍 Tre giri brevi

Se vuoi ripassare a casa, fai tre giri da 10 minuti in **giorni diversi**: valgono più di un'ora tutta in una sera. Il motivo è che la memoria si rafforza quando devi fare un piccolo sforzo per ritrovare le cose dopo qualche giorno. I tre giri sono:

1. Giro 1: ripassi soltanto le righe 🔴.
2. Giro 2: ripassi le righe 🔴 e 🟡.
3. Giro 3: ripassi tutto, con il quaderno chiuso.

<details>
<summary>🃏 <b>Perché chiudere il quaderno aiuta a ricordare?</b></summary>
Perché richiamare le informazioni da soli, senza guardarle, fissa la memoria più che rileggerle.
</details>
<details>
<summary>🃏 <b>Che cosa si ripassa nel semaforo?</b></summary>
Solo le righe segnate in rosso e in giallo, cioè quelle che non sai ancora bene.
</details>

## 🗺️ La scala del bimestre

In queste settimane sei sceso, un gradino alla volta, dentro la macchina. Ogni gradino spiega come funziona quello sopra:

<table>
  <tr><td>🎛️ <b>Sistema operativo</b></td><td>coordina tutto il computer: gestisce i processi, la memoria, i file e le periferiche, e ha al centro il kernel</td></tr>
  <tr><td>🔌 <b>Boot</b></td><td>è l'avvio: ogni programma ne fa partire un altro, in ordine (firmware, bootloader, kernel, servizi, accesso)</td></tr>
  <tr><td>💡 <b>Relè e porte</b></td><td>un interruttore sceglie se far passare la corrente, e così realizza le porte NOT, AND e OR</td></tr>
  <tr><td>🧱 <b>NAND</b></td><td>con un solo tipo di porta, la NAND, si possono costruire tutte le altre</td></tr>
  <tr><td>➕ <b>XOR e somma</b></td><td>con poche porte un circuito somma i bit e produce somma e riporto</td></tr>
</table>

*Didascalia: dal software agli interruttori. Ogni gradino poggia su quello sotto.*

### ✅ Che cosa devi saper dire a voce

Con un compagno, in due minuti, rispondete **senza guardare gli appunti** a questa domanda: *«Che cosa succede, dal pulsante di accensione fino a una somma fatta da un circuito?»* Chi parla deve nominare almeno quattro gradini della scala. L'altro conta quanti ne ha nominati e aggiunge quelli che mancano.

<details>
<summary>🃏 <b>Quali sono i cinque gradini del bimestre?</b></summary>
Sistema operativo, boot, relè e porte, NAND, XOR e somma.
</details>

## 🔎 Trova l'errore

### ✅ Errori in tabelle e sequenze

In ognuno di questi tre casi **c'è almeno un errore**. Trovalo, scrivilo e correggilo. Poi scrivi una frase che spieghi *come* lo hai scoperto (per esempio: «ho controllato la riga 1 0 con la regola della NAND»).

**Caso 1 · Tabella di NAND.**

| A | B | A NAND B |
| --- | --- | --- |
| 0 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 0 | 0 |
| 1 | 1 | 0 |

**Caso 2 · Staffetta del boot.** «Premo il pulsante. Parte il bootloader, che prepara il firmware. Poi parte il kernel, poi i servizi e infine compare la schermata di accesso.»

**Caso 3 · Due frasi.** «Il kernel è il sistema operativo intero.» · «Quando un programma deve leggere un file, comanda lui stesso il disco.»

### 🔍 Problemi che uniscono più argomenti

1. **Il circuito dello sblocco.** Il telefono mostra la schermata di accesso solo se il kernel è partito **e** i servizi sono pronti. Disegna il circuito con la porta giusta, scrivi la sua tabella di verità e indica quale gradino della sequenza di avvio (firmware, bootloader, kernel, servizi, accesso) è l'ultimo.
2. **Chi fa che cosa.** Per ognuna di queste situazioni scrivi se il lavoro è fatto dal sistema operativo o da un circuito (e in questo caso da quale porta): a) due app aperte insieme non si cancellano i dati a vicenda; b) il bit di somma vale 1 quando i due bit sommati sono diversi; c) il computer trova il kernel sul disco.
3. **Dopo il riavvio.** Il PC si riavvia da solo mentre scrivi un testo che non hai salvato. Che cosa trovi dopo il riavvio, e perché? Usa le parole *RAM* e *disco*.

<details>
<summary>🃏 <b>Come si cerca un errore in una tabella di verità?</b></summary>
Si controlla una riga alla volta, applicando la regola della porta. Per esempio, la NAND dà 0 solo quando tutti gli ingressi valgono 1, e dà 1 in tutti gli altri casi.
</details>

## 🎮 Allenamento a coppie

### ✅ Duello di flashcard

A turno, uno dei due legge una domanda dalle **flashcard** di S1-S5, senza mostrare la risposta. L'altro risponde a voce. Se risponde bene, prende un gettone. Dopo cinque domande si cambia ruolo. Vince chi ha più gettoni, ma soprattutto **vince chi scopre quali domande non sa ancora**, perché sono quelle da ripassare.

### 🔍 Costruisci tu l'esercizio

Scrivi su un foglio un esercizio **per il compagno**. Scegli un argomento dove hai segnato il rosso e scrivi anche la risposta giusta, che devi conoscere. Passa il foglio al compagno. Se il compagno non capisce che cosa deve fare, riscrivi la consegna in modo più chiaro. Spiegare bene a un altro è la prova più difficile di sapere bene una cosa.

## 🛠️ Un assaggio di Flowgorithm

### 🤓 Disegnare una decisione

Finora i circuiti decidevano con gli interruttori. Anche un programma prende decisioni, e per **raccontarle** chi lavora con i programmi spesso le **disegna**. Il disegno si chiama **diagramma di flusso** (*flowchart*): sono forme collegate da frecce, che mostrano i passi da fare e dove si deve scegliere. Oggi ne facciamo un assaggio con **Flowgorithm**, un programma gratuito che serve a disegnare diagrammi di flusso e a vederli funzionare.

<img src="Allegati/flowgorithm-editor.png" width="420" alt="Finestra di Flowgorithm con un diagramma di flusso: rettangoli gialli, parallelogrammi verdi e blu, rombi con le uscite True e False">

*Didascalia: un diagramma di Flowgorithm (un programma che fa indovinare un numero segreto). Il rombo con le uscite True e False è una decisione.*

Queste sono le forme che userai:

| Forma | A che cosa serve |
| --- | --- |
| **Ovale** | Inizio e fine del diagramma. |
| **Rettangolo** | Un'azione da eseguire. |
| **Parallelogramma** | Mostrare un messaggio o ricevere un dato. |
| **Rombo** | Una **decisione**: due uscite, vero e falso. |

*Didascalia: il rombo è la forma che ci interessa di più. Come una porta logica, guarda una condizione e fa seguire una strada se è vera e un'altra se è falsa.*

🧪 **Da frase a diagramma.** Nel modello semplificato dell'esercizio, la frase è: «il Wi-Fi si accende se la modalità aereo non è attiva **e** il router risponde». La disegni con **due rombi uno dopo l'altro**:

1. Il primo rombo chiede: «la modalità aereo è spenta?». Se la risposta è no, il Wi-Fi resta spento.
2. Se la risposta è sì, il diagramma passa al secondo rombo, che chiede: «il router risponde?». Se la risposta è no, il Wi-Fi resta spento.
3. Solo se anche questa risposta è sì, il diagramma arriva al rettangolo «Wi-Fi acceso».

È un esempio inventato: i telefoni reali possono comportarsi diversamente.

Due decisioni **una dopo l'altra** si comportano come un **AND**: per arrivare al risultato bisogna rispondere sì a tutte e due. Due strade diverse che portano allo stesso risultato si comportano come un **OR**: basta che una delle due strade abbia la risposta sì.

<img src="Allegati/flowgorithm-and-or.svg" alt="Due diagrammi di flusso: AND richiede due risposte sì in sequenza; OR raggiunge il risultato se almeno una strada ha risposta sì" width="100%">

*Didascalia: in un diagramma di flusso le domande guidano il percorso; non sono porte fisiche, ma possono esprimere condizioni AND e OR. Schema originale per questa dispensa.*

✏️ **Disegna (5 min).** Su un foglio disegna il diagramma di flusso del Wi-Fi con due rombi. Poi disegnane un altro per «suona l'allarme se la porta **o** la finestra è aperta»: quanti rombi servono? Dove si incontrano le due strade?
<details>
<summary>🃏 <b>Soluzione</b></summary>
Wi-Fi: ovale Inizio, rombo «la modalità aereo è spenta?», rombo «il router risponde?», rettangolo «Wi-Fi acceso», ovale Fine. Con una risposta no, in uno qualsiasi dei due rombi, il Wi-Fi resta spento. Allarme: servono due rombi, «la porta è aperta?» e «la finestra è aperta?». Se la risposta al primo è sì, l'allarme suona. Se è no, si passa al secondo, e se la risposta è sì suona. Le due strade con la risposta sì si incontrano nello stesso rettangolo «suona l'allarme».
</details>

🛠️ **In classe.** Il docente mostra Flowgorithm e disegna insieme a voi la decisione del Wi-Fi. Se il programma non è disponibile, basta il foglio: **l'assaggio non entra nella verifica**.

<details>
<summary>🃏 <b>Che cos'è un diagramma di flusso?</b></summary>
È un disegno che racconta i passi di un'azione, con forme collegate da frecce.
</details>
<details>
<summary>🃏 <b>Che cosa rappresenta il rombo?</b></summary>
Una decisione, con due uscite: vero e falso.
</details>
<details>
<summary>🃏 <b>Quale porta logica ricordano due rombi uno dopo l'altro?</b></summary>
L'AND: per arrivare al risultato bisogna rispondere sì a tutti e due.
</details>

## 🃏 Verbi irregolari in inglese

**Solo la tabella di destra.** Leggi prima l'infinito, cerca di ricordare da solo *past simple* e *past participle*, poi apri la tendina.

**Anki:** [scarica il mazzo dei 96 verbi irregolari](Allegati/1CI-verbi-irregolari-destra.apkg). In alternativa, puoi usare anche il [file CSV](Allegati/1CI-verbi-irregolari-destra.csv).

<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>be</b> — essere?</b></summary>
was/were · been
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>become</b> — diventare?</b></summary>
became · become
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>begin</b> — iniziare?</b></summary>
began · begun
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>bite</b> — mordere?</b></summary>
bit · bitten
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>blow</b> — soffiare?</b></summary>
blew · blown
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>break</b> — rompere?</b></summary>
broke · broken
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>bring</b> — portare?</b></summary>
brought · brought
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>build</b> — costruire?</b></summary>
built · built
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>buy</b> — comprare?</b></summary>
bought · bought
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>catch</b> — prendere/catturare?</b></summary>
caught · caught
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>choose</b> — scegliere?</b></summary>
chose · chosen
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>come</b> — venire?</b></summary>
came · come
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>cost</b> — costare?</b></summary>
cost · cost
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>cut</b> — tagliare?</b></summary>
cut · cut
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>deal</b> — trattare?</b></summary>
dealt · dealt
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>dig</b> — scavare?</b></summary>
dug · dug
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>do</b> — fare?</b></summary>
did · done
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>draw</b> — disegnare?</b></summary>
drew · drawn
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>drink</b> — bere?</b></summary>
drank · drunk
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>drive</b> — guidare?</b></summary>
drove · driven
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>eat</b> — mangiare?</b></summary>
ate · eaten
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>fall</b> — cadere?</b></summary>
fell · fallen
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>feel</b> — sentire?</b></summary>
felt · felt
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>fight</b> — combattere?</b></summary>
fought · fought
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>find</b> — trovare?</b></summary>
found · found
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>fly</b> — volare?</b></summary>
flew · flown
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>forget</b> — dimenticare?</b></summary>
forgot · forgotten
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>get</b> — ottenere?</b></summary>
got · got/gotten
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>give</b> — dare?</b></summary>
gave · given
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>go</b> — andare?</b></summary>
went · gone
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>grow</b> — crescere?</b></summary>
grew · grown
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>hang</b> — appendere?</b></summary>
hung · hung
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>have</b> — avere?</b></summary>
had · had
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>hear</b> — sentire?</b></summary>
heard · heard
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>hide</b> — nascondere?</b></summary>
hid · hidden
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>hit</b> — colpire?</b></summary>
hit · hit
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>hold</b> — tenere?</b></summary>
held · held
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>hurt</b> — ferire?</b></summary>
hurt · hurt
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>keep</b> — mantenere?</b></summary>
kept · kept
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>know</b> — sapere/conoscere?</b></summary>
knew · known
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>lead</b> — guidare?</b></summary>
led · led
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>learn</b> — imparare?</b></summary>
learnt/learned · learnt/learned
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>leave</b> — lasciare?</b></summary>
left · left
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>lend</b> — prestare?</b></summary>
lent · lent
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>let</b> — lasciare/permettere?</b></summary>
let · let
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>lose</b> — perdere?</b></summary>
lost · lost
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>make</b> — fare?</b></summary>
made · made
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>mean</b> — significare?</b></summary>
meant · meant
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>meet</b> — incontrare?</b></summary>
met · met
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>pay</b> — pagare?</b></summary>
paid · paid
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>put</b> — mettere?</b></summary>
put · put
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>read</b> — leggere?</b></summary>
read /ri:d/ · read /red/
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>ride</b> — cavalcare?</b></summary>
rode · ridden
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>ring</b> — suonare/squillare?</b></summary>
rang · rung
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>rise</b> — alzarsi?</b></summary>
rose · risen
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>run</b> — correre?</b></summary>
ran · run
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>say</b> — dire?</b></summary>
said · said
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>see</b> — vedere?</b></summary>
saw · seen
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>sell</b> — vendere?</b></summary>
sold · sold
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>send</b> — mandare?</b></summary>
sent · sent
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>set</b> — mettere/regolare?</b></summary>
set · set
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>shake</b> — scuotere?</b></summary>
shook · shaken
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>shine</b> — brillare?</b></summary>
shone · shone
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>shoot</b> — sparare?</b></summary>
shot · shot
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>show</b> — mostrare?</b></summary>
showed · shown
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>sing</b> — cantare?</b></summary>
sang · sung
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>sit</b> — sedersi?</b></summary>
sat · sat
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>sleep</b> — dormire?</b></summary>
slept · slept
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>smell</b> — odorare/profumare?</b></summary>
smelt/smelled · smelt/smelled
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>speak</b> — parlare?</b></summary>
spoke · spoken
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>spell</b> — scrivere con le lettere giuste?</b></summary>
spelt/spelled · spelt/spelled
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>spend</b> — spendere/passare tempo?</b></summary>
spent · spent
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>spit</b> — sputare?</b></summary>
spat · spat
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>split</b> — dividere?</b></summary>
split · split
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>spread</b> — diffondere/spalmare?</b></summary>
spread · spread
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>stand</b> — stare in piedi?</b></summary>
stood · stood
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>steal</b> — rubare?</b></summary>
stole · stolen
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>stick</b> — attaccare/incollare?</b></summary>
stuck · stuck
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>sting</b> — pungere?</b></summary>
stung · stung
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>stink</b> — puzzare?</b></summary>
stank · stunk
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>strike</b> — colpire?</b></summary>
struck · struck
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>swear</b> — giurare/imprecare?</b></summary>
swore · sworn
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>sweep</b> — spazzare?</b></summary>
swept · swept
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>swim</b> — nuotare?</b></summary>
swam · swum
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>swing</b> — oscillare/dondolare?</b></summary>
swung · swung
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>take</b> — prendere?</b></summary>
took · taken
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>teach</b> — insegnare?</b></summary>
taught · taught
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>tear</b> — strappare?</b></summary>
tore · torn
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>tell</b> — dire/raccontare?</b></summary>
told · told
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>think</b> — pensare?</b></summary>
thought · thought
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>throw</b> — lanciare?</b></summary>
threw · thrown
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>understand</b> — capire?</b></summary>
understood · understood
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>wake</b> — svegliarsi?</b></summary>
woke · woken
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>wear</b> — indossare?</b></summary>
wore · worn
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>win</b> — vincere?</b></summary>
won · won
</details>
<details>
<summary>🃏 <b>Quali sono il past simple e il past participle di <b>write</b> — scrivere?</b></summary>
wrote · written
</details>

## ✏️ Metti alla prova

1. **Dal tuo telefono (✅, 3 min).** Elenca i quattro lavori del sistema operativo e per ciascuno fai un esempio dal tuo telefono.
2. **La sequenza di avvio (✅, 2 min).** Scrivi da memoria i cinque passaggi del boot, in ordine. Poi controlla con la dispensa S2.
3. **Tabelle (✅, 4 min).** Scrivi le tabelle di NOT, AND e OR in una sola volta, partendo dalla riga 00.
4. **Costruisci (✅, 3 min).** Con sole NAND, disegna un NOT e un AND. Quante NAND ti servono in tutto?
5. **Somma (✅, 3 min).** Somma `1 + 1` in binario scrivendo S e C. Poi fai `0110 + 0011` in colonna.
6. **Quattro righe, tre porte (🔍, 5 min).** Una porta ha un ingresso A, un ingresso B e un'uscita. L'uscita vale 1 solo quando A e B sono diversi. Come si chiama questa porta? Costruiscila con porte note (AND, OR, NOT) e controlla con la tabella di verità.
7. **Il bug (🔍, 4 min).** Un PC mostra il messaggio «sistema operativo non trovato». Quale passaggio dell'avvio si è interrotto, e come lo capisci?
8. **Spiega a un compagno (🔍, 4 min).** Perché basta un solo tipo di porta, la NAND, per costruire tutti i circuiti? Spiegalo a voce senza guardare gli appunti.

**🚪 Uscita.** Scrivi su un foglietto: 1) un gradino del bimestre che ti è chiaro; 2) un gradino che vuoi ripassare; 3) una domanda per il docente.

## 🔗 Dove andiamo

Nella [S5](%28STU%29%201CI%20nov-dic%20S5%20-%20XOR%20e%20la%20somma.md) hai visto un circuito che somma. In questa dispensa hai rimesso insieme tutto il bimestre. La prossima settimana c'è la verifica: ti spiegheremo come è fatta, che cosa portare e come leggere gli errori. A gennaio il rombo tornerà importante, perché un **algoritmo** è l'elenco dei passi per risolvere un problema, e si può disegnare proprio come un diagramma di decisioni.

## 📚 Fonti e risorse

- [Diagramma di flusso (Wikipedia)](https://it.wikipedia.org/wiki/Diagramma_di_flusso): le forme dei diagrammi di flusso. Guarda soprattutto la tabella dei simboli.
- [Flowgorithm - Condizione](https://www.youtube.com/watch?v=GtM0pz736LA) · schOOl's in!, **8 min 12 s**, in italiano: guarda come si rappresenta una condizione con il rombo.
- [Flowgorithm (Wikipedia, in inglese)](https://en.wikipedia.org/wiki/Flowgorithm): che cos'è il programma e a che cosa serve. Leggi l'introduzione.
- [Nandgame](https://nandgame.com/): per ripassare le porte giocando, a casa solo se vuoi.
- **Crediti immagine:** «Flowgorithm Editor», schermata del programma Flowgorithm, licenza [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), da [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Flowgorithm_Editor.png).

---

⬅️ [S5 - XOR e la somma](%28STU%29%201CI%20nov-dic%20S5%20-%20XOR%20e%20la%20somma.md) · 🏠 [Indice](../README.md) · S7 - Verifica e recupero ➡️

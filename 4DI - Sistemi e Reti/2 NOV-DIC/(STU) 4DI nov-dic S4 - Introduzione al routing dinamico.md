⬅️ [S3](./%28STU%29%204DI%20nov-dic%20S3%20-%20Routing%20statico.md) · 🏠 [Indice](../README.md) · [S5](./%28STU%29%204DI%20nov-dic%20S5%20-%20Ripasso%20e%20recupero.md) ➡️

# Introduzione al routing dinamico

**4DI · Novembre-Dicembre · S4 · Teoria**

⏱️ **Tempo di studio: circa 45 minuti**, comprese le attività brevi. ✅ essenziale: 30 min. 🔍 per capire fino in fondo: 15 min. 🤓 facoltativo. Nessun compito a casa obbligatorio.

> **Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo · 🧪 esempio · ⚠️ errore comune · 🧠 da ricordare · ✏️ da fare · 🃏 flashcard · 🎮 interazione · 🗺️ mappa

Quando apri un sito dal telefono, i pacchetti attraversano diversi router per raggiungere il server. Se un collegamento si guasta, potrebbe esserci un altro percorso. Per usarlo, però, i router devono conoscerlo e aggiornare le proprie tabelle di routing.

Con il **routing dinamico**, i router si scambiano informazioni sulla rete e aggiornano automaticamente le rotte quando la rete cambia. Per farlo usano un **protocollo di routing**: un insieme di regole che stabilisce quali messaggi scambiare e come usarli per scegliere le rotte. L'aggiornamento richiede tempo. Se non esiste un percorso alternativo, i router possono segnalare che la destinazione non è raggiungibile.

## 🗺️ Mappa

<img src="Allegati/4di-nov-dic-s4-introduzione-al-routing-dinamico-mappa-1.svg" alt="Mappa degli argomenti: routing dinamico" width="100%">

## Il routing dinamico adatta le rotte ai guasti

### ✅ Esempio con tre sedi e un collegamento guasto

🧪 Un'azienda ha uffici a **Vigevano**, un magazzino a **Mortara** e i server a **Pavia**. Nello schema, i router delle tre sedi sono indicati con le lettere A, B e C. Un PC degli uffici deve raggiungere un server nella rete `192.168.30.0/24`, collegata al router C.

I router sono collegati a due a due: A–B, B–C e A–C. Se uno dei tre collegamenti si interrompe, gli altri due possono ancora permettere ai pacchetti di arrivare a destinazione.

<img src="Allegati/s4-rete-tre-sedi.svg" alt="A, uffici di Vigevano, è collegato a B, magazzino di Mortara, con costo 1 e a C, server di Pavia, con costo 5. B e C sono collegati con costo 2. La rete 192.168.30.0/24 è dietro C." width="740">

*Scenario e costi inventati. Le linee rappresentano collegamenti fra router, non necessariamente singoli cavi stesi fra le città.*

<img src="Allegati/router-cisco-1900.jpg" alt="Un router Cisco 1900 Series montato in un armadio per apparati di rete; sopra si trova un altro dispositivo." width="560">

*Un router reale in un armadio di rete: il Cisco è l'apparato largo in basso. Nello schema, ciascun riquadro A, B o C rappresenta un router. La foto non rappresenta le sedi del caso inventato.*

Il **costo** è un numero che i router usano per confrontare i percorsi. Non è un prezzo: è un valore che il software del router usa nei suoi calcoli. Per esempio, il router A può associare il valore **5** alla propria interfaccia verso C. Un'**interfaccia** è un punto di collegamento con una rete, come una porta di rete del router.

Da dove arriva il numero? Dipende dal protocollo e dalla configurazione. Per esempio, con **OSPF** (*Open Shortest Path First*), chi gestisce la rete può impostare il costo di un'interfaccia. Su alcuni dispositivi il costo viene calcolato a partire dalla capacità configurata del collegamento, per esempio 100 Mbit/s: una capacità maggiore può dare un costo più basso. Il costo non misura la velocità effettiva in quel momento: anche un collegamento con costo basso può essere congestionato.

Nel nostro esempio, i costi **1, 2 e 5 sono inventati**: non indicano caratteristiche reali delle linee. Per confrontare due percorsi, sommiamo i costi dei collegamenti attraversati e scegliamo il totale più basso. Per concentrarci sui collegamenti fra le sedi, assegniamo costo **0** al tratto fra C e la sua LAN (*Local Area Network*, rete locale).

Da A, per arrivare alla LAN, ci sono due percorsi possibili:

| Percorso verso `192.168.30.0/24` | Calcolo | Costo |
|---|---|---|
| A → C → LAN | 5 + 0 | **5** |
| A → B → C → LAN | 1 + 2 + 0 | **3**, preferito |

Nella tabella di A non serve scrivere l'intero itinerario. La riga per la LAN indica il **prossimo passo** (*next hop*), cioè il router vicino a cui A consegna il pacchetto: qui **B**. Quando B riceve il pacchetto, consulta la propria tabella e sceglie a sua volta il passo successivo.

Il collegamento B–C si interrompe. A–B e A–C funzionano ancora: A potrebbe quindi raggiungere la LAN passando direttamente da C. **Come fa A a sapere che deve cambiare percorso?**

<details>
<summary>🃏 <b>Che cos'è il costo di un collegamento nel nostro esempio?</b></summary>
È un numero associato al collegamento che i router usano per confrontare i percorsi; i valori 1, 2 e 5 sono inventati, non misure di velocità o prezzi.
</details>

<details>
<summary>🃏 <b>Perché A preferisce passare da B, pur avendo un collegamento diretto con C?</b></summary>
Perché A confronta i costi totali dei due percorsi: passando da B il totale è 3, mentre il collegamento diretto con C costa 5. Un percorso con meno collegamenti non ha sempre il costo minore.
</details>

### ✅ Alle rotte statiche mancano sistemi di controllo

Supponiamo che i router abbiano **solo rotte statiche scritte a mano**, senza rotte di riserva e senza sistemi automatici di controllo. Per raggiungere la LAN, la tabella di A indica **B** come prossimo passo; quella di B indica **C**.

<iframe src="Allegati/s4-rotte-statiche-guasto.html" title="Un pacchetto e un guasto con rotte statiche" width="100%" height="1100" style="border:0;max-width:640px" loading="lazy"></iframe>

🎮 **Prova:** segui il pulsante: invia il pacchetto, interrompi B–C e invialo di nuovo. [Apri la visualizzazione a pagina intera](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s4-rotte-statiche-guasto.html).

Quando B–C si guasta, **B se ne accorge**: il collegamento guasto è suo e non può più usarlo. **A, invece, vede ancora funzionare A–B** e continua a mandare i pacchetti a B. B non ha un'altra rotta configurata per la LAN e li scarta. Il collegamento A–C funziona, ma A non ha una rotta configurata che lo usi.

⚠️ Esistono anche configurazioni statiche con rotte di riserva e controlli automatici: qui le abbiamo escluse per concentrarci sul problema.

Il routing dinamico permette ai router di scambiarsi informazioni e aggiornare le rotte. Vedremo due modi diversi per farlo: **Distance Vector** e **Link State**.

✏️ **Trova l'errore (2 min).** Uno studente scrive: «A sa subito che B–C è rotto, perché A è vicino a B». Correggi la frase: scrivi che cosa A può osservare da solo e che cosa invece deve venire a sapere da qualcun altro.

<details>
<summary>🃏 <b>Soluzione</b></summary>
A può osservare da solo che il proprio collegamento A–B funziona. Per sapere che B–C è guasto, A deve ricevere un messaggio che riguardi quel collegamento. Essere vicino a B non significa vedere tutti i collegamenti di B.
</details>

<details>
<summary>🃏 <b>Perché una strada alternativa fisica può non bastare?</b></summary>
Perché i router devono anche avere una rotta che usi quella strada. Nel caso statico A continua a scegliere B, e B non ha nessuna alternativa configurata.
</details>

## Distance Vector usa le distanze annunciate dai vicini

### ✅ Il router sceglie il vicino con il costo totale minore

Un **vicino** è un router raggiungibile direttamente, senza passare da altri router. Per esempio, B e C sono vicini di A. Nel **Distance Vector** ogni router comunica ai vicini le destinazioni che conosce e il costo per raggiungerle. Per esempio, B dice ad A: «io raggiungo `192.168.30.0/24` con costo 2».

Questo messaggio, chiamato **annuncio**, aiuta A a scegliere una rotta. I pacchetti che trasportano la richiesta del PC al server seguono poi la rotta scelta.

Ecco come A costruisce la propria rotta **prima del guasto**. A riceve due annunci e calcola il costo di ciascuno:

| Informazione disponibile ad A | Che cosa ne ricava A |
|---|---|
| C annuncia: «LAN, costo 0»; il collegamento A–C costa 5 | Passando da C: **5 + 0 = 5** |
| B annuncia: «LAN, costo 2»; il collegamento A–B costa 1 | Passando da B: **1 + 2 = 3** |
| A confronta 5 e 3 e preferisce 3 | A inserisce nella tabella **LAN → B, costo 3** |

<iframe src="Allegati/s4-distance-vector.html" title="Distance Vector: annunci e calcolo delle distanze" width="100%" height="1400" style="border:0;max-width:640px" loading="lazy"></iframe>

🎮 **Prova:** segui gli annunci e confronta i due calcoli di A. Poi interrompi B–C e osserva che cosa cambia. [Apri Distance Vector a pagina intera](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s4-distance-vector.html).

<u>Per calcolare il costo passando da un vicino, il router somma il costo del collegamento fino a quel vicino e la distanza che il vicino annuncia.</u>

In questo esempio A sceglie **B come next hop**: B ha annunciato il costo 2 e A ha calcolato che, passando da B, il costo totale è 3. A può fare questo calcolo senza sapere quale percorso B usa per arrivare alla LAN.

✏️ **Completa il calcolo (2 min).** Un altro vicino, D, annuncia la stessa LAN con costo 4, e il collegamento A–D costa 2. Completa la frase «passando da D il costo è …». Poi rispondi: A deve sostituire la rotta di costo 3 che passa da B?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Passando da D il costo è 2 + 4 = 6. No, A non deve sostituire la rotta: con tutti i collegamenti funzionanti, il costo 3 passando da B è minore di 6. L'errore da evitare è confrontare il 4 annunciato da D con il 3 della tabella di A. Sono due distanze misurate da punti diversi: il 4 parte da D, il 3 parte da A.
</details>

<details>
<summary>🃏 <b>Quali dati minimi annuncia B e come trova A il next hop?</b></summary>
B annuncia una destinazione e il costo per raggiungerla da B. A aggiunge il costo del collegamento A–B; se il totale è il più basso, sceglie B come next hop.
</details>

### 🔍 Le notizie vecchie dopo un guasto creano cicli

Dopo il guasto B–C, la tabella di A contiene ancora **LAN → B, costo 3**. A non sa ancora che la strada offerta da B non funziona più, quindi continua a usare una rotta ormai superata.

Nella visualizzazione precedente puoi seguire una possibile sequenza di annunci. Supponiamo che B non consideri come alternativa la vecchia rotta di A, perché quella rotta passava proprio da B. Vedremo subito perché questa precauzione è importante.

| Passo | Informazione nuova | Effetto |
|---|---|---|
| 1. B si accorge del guasto | B non può più usare il collegamento con C | B non ha, per ora, nessuna rotta verso la LAN |
| 2. B manda un annuncio ad A | «La LAN da me non è raggiungibile» | A elimina l'offerta di B e sceglie C: **5 + 0 = 5** |
| 3. A manda un annuncio a B | «Ora raggiungo la LAN con costo 5» | B sceglie A: **1 + 5 = 6** |

Ora i pacchetti per la LAN che partono da B seguono il percorso **B → A → C → LAN**. A non passa più da B, quindi i pacchetti non tornano indietro.

⚠️ **Perché abbiamo fatto l'ipotesi iniziale?** Senza questa cautela, B potrebbe dare retta al vecchio annuncio di A, «LAN con costo 3», e calcolare 1 + 3 = 4 passando da A. Ma A raggiunge la LAN proprio passando da B: i pacchetti rimbalzerebbero fra A e B senza arrivare. I protocolli reali hanno meccanismi per limitare questi problemi, ma non basta «avvisare i vicini» per garantire che tutti si aggiornino in modo corretto.

<iframe src="Allegati/s4-ciclo-poison-reverse.html" title="Distance Vector: ciclo fra router e protezione poison reverse" width="100%" height="1250" style="border:0;max-width:640px" loading="lazy"></iframe>

🎮 **Prova:** segui prima «Senza protezione» e osserva il pacchetto che torna ad A. Poi scegli «Con poison reverse» e confronta l'annuncio che A invia a B **prima** del guasto. [Apri la visualizzazione a pagina intera](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s4-ciclo-poison-reverse.html).

<details>
<summary>🃏 <b>Perché B non può fidarsi della vecchia distanza 3 annunciata da A?</b></summary>
Perché la strada di A passava proprio da B. Se B scegliesse A, i pacchetti tornerebbero a B e formerebbero un ciclo.
</details>

### 🤓 RIP evita i cicli diretti con il poison reverse

**RIP** (*Routing Information Protocol*) è un protocollo Distance Vector descritto nella **RFC 1058**, un documento tecnico della IETF (*Internet Engineering Task Force*, la comunità che sviluppa gli standard di Internet). RIP usa come costo il numero di salti fra router, quindi **i nostri costi 1, 2 e 5 non sono una simulazione fedele di RIP**.

Una protezione contro il ciclo appena visto si chiama **poison reverse**. Se A raggiunge la LAN passando da B, A la annuncia **a B** come irraggiungibile, invece di offrirgli la propria rotta come alternativa. A può continuare ad annunciare la rotta agli altri vicini. Il poison reverse impedisce il ciclo fra A e B descritto qui, ma **non impedisce tutti i cicli possibili in reti più grandi**. La simulazione finale usa questa regola.

Nella visualizzazione qui sopra, scegli «Con poison reverse» per vedere come cambia l'annuncio di A a B e perché, dopo il guasto, B non sceglie la vecchia rotta di A.

<details>
<summary>🃏 <b>Quale falsa alternativa cerca di impedire il poison reverse?</b></summary>
Impedisce che B scelga A per una destinazione che A raggiunge passando proprio da B. A dice a B: «non usarmi per tornare da te».
</details>

## Link State costruisce una mappa dei collegamenti

### ✅ I router diffondono i collegamenti per creare la mappa

Nel **Link State** ogni router descrive i propri collegamenti e i loro costi. I router **diffondono** queste descrizioni: quando un router riceve un nuovo annuncio, lo inoltra ai propri vicini, e così via. In questo modo l'annuncio raggiunge gli altri router della rete considerata, per esempio quella di un'azienda.

La differenza rispetto a Distance Vector sta nel **contenuto dell'annuncio**. Con Distance Vector, B diceva ad A: «da me la LAN costa 2». Con Link State, B dice: «sono collegato ad A con costo 1 e a C con costo 2». A raccoglie anche gli annunci degli altri router, costruisce una mappa della rete e calcola da sé come raggiungere la LAN.

Prima del guasto, gli annunci del nostro esempio sono questi:

| Chi origina l'annuncio | Contenuto sui collegamenti fra router |
|---|---|
| A | «Sono collegato a B, costo 1, e a C, costo 5» |
| B | «Sono collegato ad A, costo 1, e a C, costo 2» |
| C | «Sono collegato ad A, costo 5, e a B, costo 2» |

Per raggiungere la LAN i router devono sapere anche **dove si trova**. Nel nostro modello C annuncia anche il proprio collegamento alla LAN, con costo 0.

Ogni router esegue poi tre operazioni:

1. **Raccoglie gli annunci** e con quelli ricostruisce la mappa: router, collegamenti e reti.
2. **Calcola i percorsi partendo da sé stesso**. Per esempio A confronta il percorso A–C, costo 5, con il percorso A–B–C, costo 3.
3. **Ricava il primo passo** di ogni percorso scelto e aggiorna la propria tabella. Per A, la riga diventa LAN → B.

<iframe src="Allegati/s4-annunci-routing.html?metodo=link" title="Link State: diffusione degli annunci e costruzione della mappa" width="100%" height="850" style="border:0;max-width:640px" loading="lazy"></iframe>

🎮 **Prova:** segui un annuncio di C inoltrato da B e osserva la mappa di A prima e dopo il guasto. [Apri Link State a pagina intera](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s4-annunci-routing.html?metodo=link).

<u>Nel nostro esempio, quando tutti i router hanno ricevuto gli annunci, hanno la stessa mappa ma non la stessa tabella.</u> Ogni router calcola i percorsi partendo da sé stesso: A sceglie B come next hop verso la LAN, mentre B sceglie C.

✏️ **Correggi il messaggio (2 min).** Uno studente scrive: «Con Link State, B manda a tutti una riga della sua tabella: LAN → C». Riscrivi un annuncio corretto per questo metodo.

<details>
<summary>🃏 <b>Soluzione</b></summary>
«B è collegato ad A con costo 1 e a C con costo 2». Un annuncio Link State descrive i collegamenti di B, non il next hop che B ha scelto verso la LAN. Gli altri router diffondono l'annuncio e lo usano per costruire la mappa.
</details>

<details>
<summary>🃏 <b>Perché una mappa comune non produce tabelle identiche?</b></summary>
Perché ogni router calcola i percorsi partendo da sé stesso. Prima del guasto, per esempio, A sceglie B come next hop verso la LAN, mentre B sceglie C.
</details>

### 🔍 Dopo un guasto i router aggiornano la mappa

Quando B e C si accorgono che il loro collegamento è caduto, ciascuno manda un nuovo annuncio. Per esempio B annuncia ora **«ho soltanto il collegamento con A, costo 1»**: rispetto all'annuncio precedente non c'è più il collegamento con C.

Puoi rivedere il guasto negli ultimi passi della visualizzazione Link State qui sopra.

1. A riceve il nuovo annuncio e toglie il collegamento B–C dalla propria mappa.
2. Il percorso A–B–C ora non esiste più. A ricalcola e sceglie il percorso **A–C, costo 5**.
3. B, con la mappa aggiornata, calcola il percorso **B–A–C, costo 1 + 5 = 6**.

A riceve la notizia del guasto e calcola da solo il nuovo percorso: B non gli dice «usa C». Gli annunci hanno un numero di versione: un router può così distinguere un annuncio nuovo da uno già ricevuto, senza continuare a inoltrare la stessa notizia.

⚠️ **E prima che A si sia aggiornato?** B può avere già calcolato «passo da A», mentre A ha ancora nella tabella «passo da B». Un pacchetto per la LAN può allora andare **A → B → A**. Anche con Link State possono verificarsi cicli temporanei, perché i router non aggiornano le tabelle tutti nello stesso istante.

<details>
<summary>🃏 <b>Che cosa riceve A dopo il guasto, e che cosa deve calcolare?</b></summary>
A riceve un annuncio sui collegamenti, per esempio che B non è più collegato a C. Poi calcola da solo il nuovo percorso A–C, di costo 5.
</details>

### 🤓 OSPF applica il Link State dividendo la rete in aree

**OSPF** è un protocollo Link State usato nelle reti aziendali e descritto nella **RFC 2328**. Una rete OSPF può essere divisa in parti chiamate **aree**: ogni router costruisce la mappa delle aree a cui appartiene, non una mappa di tutta Internet. Qui basta riconoscere il principio, senza imparare le configurazioni.

<details>
<summary>🃏 <b>Quale metodo usa OSPF e su quale informazione lavora?</b></summary>
Usa il Link State: ogni router calcola i percorsi dalle informazioni sui collegamenti della propria rete, non da una mappa di tutta Internet.
</details>

## I tre metodi reagiscono diversamente a un guasto

### ✅ Messaggi diversi portano alla stessa destinazione

Dopo la caduta di B–C, i tre metodi lavorano con informazioni diverse, ma A deve arrivare alla stessa destinazione, la LAN.

<img src="Allegati/s4-messaggi-routing.svg" alt="Confronto: nel Distance Vector B comunica ad A la distanza 2 dalla LAN e A aggiunge il costo 1 per raggiungere B; nel Link State B annuncia i propri collegamenti A costo 1 e C costo 2, da diffondere per costruire la mappa." width="740">

*Confronto fra i messaggi inviati da B prima del guasto.*

| Aspetto | Statico del nostro caso | Distance Vector | Link State |
|---|---|---|---|
| Da dove arrivano le rotte | Una persona le scrive a mano | Le distanze annunciate dai vicini | Il calcolo di ogni router sulla mappa costruita con gli annunci |
| Notizia dopo il guasto | Nessuno scambio di messaggi | «Da me la LAN non è più raggiungibile» | «Il mio collegamento con C non c'è più» |
| Che cosa fa A | Una persona deve cambiare la configurazione | Confronta le offerte rimaste: passando da C costa 5 | Toglie B–C dalla mappa e ricalcola: passando da C costa 5 |

Il routing dinamico richiede risorse: i messaggi **occupano banda** e i router devono **conservare informazioni ed eseguire calcoli**. Le rotte statiche restano utili per percorsi semplici che cambiano raramente. Il routing dinamico riduce il lavoro manuale quando la rete cresce o cambia spesso.

### 🔍 La convergenza allinea le tabelle dopo un guasto

La **convergenza** è il processo con cui i router aggiornano le proprie informazioni dopo un cambiamento della rete, finché le rotte sono coerenti fra loro e smettono di cambiare. Nel nostro esempio, dopo il guasto A sceglie C e B sceglie A: entrambi hanno una rotta funzionante verso la LAN.

La convergenza richiede tempo: i router devono rilevare il guasto, scambiarsi gli aggiornamenti e calcolare le nuove rotte. Non si può dire che Distance Vector sia sempre più rapido di Link State, o viceversa: dipende dal protocollo, dalla rete e dalle impostazioni.

🎮 **Tre sedi, una linea interrotta** — stessi collegamenti, tre metodi. La rete parte già stabile. Puoi interrompere una linea, provare a inviare un pacchetto e consegnare **un aggiornamento alla volta**. I clic mostrano l'ordine degli eventi, non secondi reali.

<iframe src="Allegati/s4-routing-dinamico.html" title="Simulazione del routing fra tre sedi: guasto, aggiornamenti e percorso dei pacchetti" width="100%" height="1250" style="border:0;max-width:760px" loading="lazy"></iframe>

🎮 [Apri l'interazione a pagina intera](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s4-routing-dinamico.html) — link utilizzabile anche da GitHub, dove il riquadro incorporato non compare.

✏️ **Prevedi → osserva → spiega (6 min).**
1. In **Distance Vector**, interrompi B–C. Prima di inviare un pacchetto da A, prevedi dove si fermerà; poi invialo senza consegnare gli aggiornamenti.
2. Consegna un messaggio alla volta. Quale messaggio fa cambiare la tabella di A? Perché alla fine B ha costo 6?
3. Ripeti la prova in **Link State** e poi in **Statico**. Confronta che cosa dicono i messaggi, non quanti clic servono.

<details>
<summary>🃏 <b>Soluzione</b></summary>
In Distance Vector, subito dopo il guasto A sceglie ancora B come next hop. B però non ha una rotta utilizzabile e il pacchetto si ferma lì. Poi B manda ad A il messaggio «LAN irraggiungibile da me». A sceglie C con costo 5 e annuncia a B questa distanza, quindi B calcola 1 + 5 = 6. In Link State B calcola subito la strada passando da A. Finché A non riceve l'annuncio di B, il pacchetto può fare A → B → A. Quando l'annuncio arriva, A toglie B–C dalla mappa e sceglie C. Nello statico non arriva nessun aggiornamento: A continua a scegliere B, dove il pacchetto viene scartato. I clic non misurano la velocità dei protocolli.
</details>

✏️ **Cambia il guasto (2 min).** Ora interrompi **A–B**, non B–C. Che differenza c'è per A rispetto a prima? In Distance Vector o in Link State, A deve aspettare che B gli comunichi il guasto prima di poter scegliere C?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Il guasto riguarda un collegamento di A. Dopo averlo rilevato, A può smettere di usare B senza aspettare un messaggio da B. Con le informazioni che ha già, nel modello dinamico A sceglie C, con costo 5. Nello statico, senza rotta di riserva, A perde l'unica rotta configurata verso la LAN. Accorgersi di un guasto e conoscere un percorso alternativo sono due cose diverse.
</details>

<details>
<summary>🃏 <b>Perché un pacchetto può perdersi anche con il routing dinamico?</b></summary>
Perché può viaggiare durante la convergenza, quando una tabella usa ancora informazioni vecchie. Per esempio A manda il pacchetto a B prima di sapere che B–C è caduto.
</details>

## 🎮 Mettiti alla prova

[**Operazione Next Hop**](./Operazione%20Next%20Hop.html) · [Apri su GitHub Pages](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Operazione%20Next%20Hop.html)

Metti alla prova le tue scelte di instradamento: completa le rotte e verifica se i pacchetti arrivano a destinazione.

## 🎮 Una rete più grande mette alla prova i due metodi

Queste visualizzazioni facoltative usano la stessa rete inventata di **sei router**: la LAN da raggiungere è collegata a F. Inizia dalla rete funzionante, poi interrompi un collegamento e osserva che cosa cambia.

**Distance Vector.** Ogni router confronta le distanze annunciate dai vicini. Scegli un router per vedere i suoi calcoli: il simbolo ∞ indica una strada non disponibile o non offerta a quel vicino.

<iframe src="Allegati/s4-routing-rete-grande.html?metodo=distance" title="Distance Vector in una rete di sei router" width="100%" height="1550" style="border:0;max-width:1100px" loading="lazy"></iframe>

🎮 **Prova:** scambia i turni fino alla stabilità, poi interrompi D–E e segui le nuove distanze. [Apri Distance Vector a pagina intera](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s4-routing-rete-grande.html?metodo=distance).

**Link State e Dijkstra.** I router diffondono gli annunci sui propri collegamenti. Quando la mappa è completa, l'**algoritmo di Dijkstra** calcola i percorsi dal router scelto: a ogni passo rende definitivo il costo provvisorio più basso e verifica se può migliorare i costi dei vicini. Alla fine puoi leggere il percorso verso F e il suo primo passo.

<iframe src="Allegati/s4-routing-rete-grande.html?metodo=link" title="Link State e algoritmo di Dijkstra in una rete di sei router" width="100%" height="2100" style="border:0;max-width:1100px" loading="lazy"></iframe>

🎮 **Prova:** diffondi gli annunci, osserva i passi di Dijkstra dal router A e poi ripeti dopo il guasto D–E. [Apri Link State e Dijkstra a pagina intera](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s4-routing-rete-grande.html?metodo=link).

I turni sono una semplificazione per vedere i passaggi: non rappresentano tempi reali e non sono una riproduzione completa di RIP o OSPF. Nel modello Link State il calcolo parte dopo la diffusione; un router reale può ricalcolare anche prima.

## 📚 Fonti e risorse

- [RFC 1058, §2 e §2.2](https://www.rfc-editor.org/rfc/rfc1058.html#section-2): principio Distance Vector e problemi del passaparola; §2.2.1 per split horizon e poison reverse. Documento di consultazione, non da studiare integralmente.
- [RFC 2328, §1.1](https://www.rfc-editor.org/rfc/rfc2328.html#section-1.1): panoramica Link State, diffusione degli annunci e calcolo dei percorsi in OSPF; [appendice C.3](https://www.rfc-editor.org/rfc/rfc2328.html#appendix-C.3) per il costo configurabile delle interfacce.
- Foto [Router Cisco 1900 series](https://commons.wikimedia.org/wiki/File:Router_Cisco_1900_series.jpg), **Maraguache**, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), ridimensionata; nessun rapporto con l'azienda immaginaria.
- Schemi e visualizzazioni originali per questa dispensa. Le sequenze sono modelli didattici, non emulazioni complete di RIP o OSPF. Il simulatore finale osserva una sola LAN, con collegamenti bidirezionali, rete inizialmente stabile, rilevamento locale immediato al clic, consegna ordinata dei messaggi e poison reverse nel Distance Vector.

---

⬅️ [S3](./%28STU%29%204DI%20nov-dic%20S3%20-%20Routing%20statico.md) · 🏠 [Indice](../README.md) · [S5](./%28STU%29%204DI%20nov-dic%20S5%20-%20Ripasso%20e%20recupero.md) ➡️

⬅️ [S3](./%28STU%29%204DI%20nov-dic%20S3%20-%20Routing%20statico.md) · 🏠 [Indice](../README.md) · [S5](./%28STU%29%204DI%20nov-dic%20S5%20-%20Ripasso%20e%20recupero.md) ➡️

# Introduzione al routing dinamico

**4DI · Novembre-Dicembre · S4 · Teoria**

⏱️ **Tempo di studio: circa 45 minuti**, comprese le attività brevi. ✅ essenziale: 30 min. 🔍 per capire fino in fondo: 15 min. 🤓 facoltativo. Nessun compito a casa obbligatorio.

> **Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo · 🧪 esempio · ⚠️ errore comune · 🧠 da ricordare · ✏️ da fare · 🃏 flashcard · 🎮 interazione · 🗺️ mappa

Quando apri un sito dal telefono, i pacchetti attraversano diversi router per raggiungere il server. Se un collegamento della rete si guasta, può esistere un altro percorso: i router devono però scoprirlo e aggiornare le proprie tabelle di routing.

Il **routing dinamico** permette ai router di scambiarsi informazioni sulla rete e di aggiornare automaticamente le rotte quando la rete cambia. Per farlo usano un **protocollo di routing**: un insieme di regole che stabilisce quali messaggi scambiare e come usarli per scegliere le rotte. L'aggiornamento non è istantaneo e non può inventare un percorso se non ne esiste uno funzionante.

## 🗺️ Mappa

<img src="Allegati/4di-nov-dic-s4-introduzione-al-routing-dinamico-mappa-1.svg" alt="Mappa degli argomenti: routing dinamico" width="100%">

## Perché serve il routing dinamico

### ✅ Tre sedi e un collegamento guasto

🧪 Un'azienda ha uffici a **Vigevano (A)**, un magazzino a **Mortara (B)** e i server a **Pavia (C)**. Un PC degli uffici deve raggiungere un server della rete `192.168.30.0/24`, collegata a C. Le tre sedi sono collegate a due a due: A–B, B–C e A–C. Se uno di questi collegamenti si interrompe, gli altri due permettono ancora di arrivare a destinazione.

<img src="Allegati/s4-rete-tre-sedi.svg" alt="A, uffici di Vigevano, è collegato a B, magazzino di Mortara, con costo 1 e a C, server di Pavia, con costo 5. B e C sono collegati con costo 2. La rete 192.168.30.0/24 è dietro C." width="740">

*Scenario e costi inventati. Le linee rappresentano collegamenti fra router, non necessariamente singoli cavi stesi fra le città.*

Il **costo** è un numero che il protocollo di routing usa per confrontare i percorsi: non è una quantità di denaro da pagare né una proprietà fisica del cavo. Per esempio, il router A può avere associato il valore **5** alla propria interfaccia verso C. Un'**interfaccia** è il punto di collegamento con una rete, come una porta di rete del router. Il valore è un dato usato dal software del router nei suoi calcoli e può essere comunicato agli altri router nei messaggi di routing.

Da dove arriva il numero? Dipende dal protocollo e dalla configurazione. Per esempio, con **OSPF** (*Open Shortest Path First*) il costo di un'interfaccia può essere impostato da chi gestisce la rete oppure calcolato dal dispositivo in base alla capacità configurata del collegamento: una capacità maggiore può corrispondere a un costo minore. Con **RIP** (*Routing Information Protocol*), invece, si conta il numero di salti fra router. Il costo quindi non è necessariamente una misura della velocità effettiva: un collegamento può essere congestionato anche se ha un costo basso.

Nel nostro modello i costi **1, 2 e 5 sono assegnati per l'esempio**: non indicano velocità o caratteristiche reali delle linee. Per confrontare i percorsi, sommiamo i costi dei collegamenti attraversati e scegliamo il totale più basso. Per concentrarci sui collegamenti fra le sedi, assegniamo costo **0** al tratto fra C e la sua LAN (*Local Area Network*, rete locale).

Da A, per arrivare alla LAN, ci sono due percorsi possibili:

| Percorso verso `192.168.30.0/24` | Calcolo | Costo |
|---|---|---|
| A → C → LAN | 5 + 0 | **5** |
| A → B → C → LAN | 1 + 2 + 0 | **3**, preferito |

Nella tabella di A non serve scrivere l'intero itinerario. Basta scrivere il **prossimo passo** (*next hop*), cioè il router vicino a cui A consegna il pacchetto: qui **B**. Quando B riceve il pacchetto, consulta la propria tabella e sceglie a sua volta il passo successivo.

Alle 10:15 il collegamento B–C si interrompe. Gli altri due collegamenti, A–B e A–C, funzionano ancora, quindi una strada alternativa esiste: A–C. La domanda è: **come fa A a sapere che deve usarla?**

<img src="Allegati/router-cisco-1900.jpg" alt="Un router Cisco 1900 Series montato in un armadio per apparati di rete; sopra si trova un altro dispositivo." width="560">

*Un router reale in un armadio di rete: il Cisco è l'apparato largo in basso. Nello schema ogni cerchio sostituisce un apparato di questo tipo, non un'intera città. La foto non rappresenta le sedi del caso inventato.*

<details>
<summary>🃏 <b>Che cos'è il costo di un collegamento nel nostro esempio?</b></summary>
È un numero associato al collegamento che i router usano per confrontare i percorsi; i valori 1, 2 e 5 sono inventati, non misure di velocità o prezzi.
</details>

<details>
<summary>🃏 <b>Perché A preferisce passare da B, pur avendo un collegamento diretto con C?</b></summary>
Perché A confronta i costi totali dei due percorsi: passando da B il totale è 3, mentre il collegamento diretto con C costa 5. Un percorso con meno collegamenti non ha sempre il costo minore.
</details>

### ✅ Che cosa manca alle rotte statiche

Supponiamo che i router abbiano **solo rotte statiche scritte a mano**, senza rotte di riserva e senza sistemi automatici di controllo. Per raggiungere la LAN, la tabella di A indica **B** come prossimo passo; quella di B indica **C**.

<iframe src="Allegati/s4-rotte-statiche-guasto.html" title="Un pacchetto e un guasto con rotte statiche" width="100%" height="820" style="border:0;max-width:640px" loading="lazy"></iframe>

🎮 **Prova:** invia il pacchetto, interrompi B–C e invialo di nuovo. Osserva le tabelle e il collegamento A–C. [Apri la visualizzazione a pagina intera](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s4-rotte-statiche-guasto.html).

Quando B–C si guasta, **B se ne accorge**: il collegamento guasto è suo e non può più usarlo. **A, invece, vede ancora funzionare A–B** e continua a mandare i pacchetti a B. B non ha un'altra rotta configurata per la LAN e li scarta. Il collegamento A–C funziona, ma A non ha una rotta configurata che lo usi.

⚠️ Non è vero che «un router con rotte statiche non si accorge dei guasti»: si accorge dei guasti ai propri collegamenti. Il limite è un altro: <u>un router con sole rotte statiche non scopre da solo un nuovo percorso quando la rete cambia.</u> Esistono configurazioni statiche con rotte di riserva e controlli automatici. Qui le abbiamo escluse per mettere in evidenza il problema.

Il routing dinamico affronta questo problema facendo scambiare informazioni ai router. Vedremo due metodi. Nel **Distance Vector** i router si scambiano le distanze verso le destinazioni. Nel **Link State** i router diffondono lo stato dei propri collegamenti.

✏️ **Trova l'errore (2 min).** Uno studente scrive: «A sa subito che B–C è rotto, perché A è vicino a B». Correggi la frase: scrivi che cosa A può osservare da solo e che cosa invece deve venire a sapere da qualcun altro.

<details>
<summary>🃏 <b>Soluzione</b></summary>
A può osservare da solo che il proprio collegamento A–B funziona. Per sapere che B–C è guasto, A deve ricevere un messaggio che riguardi quel collegamento. Essere vicino a B non significa vedere tutti i collegamenti di B.
</details>

<details>
<summary>🃏 <b>Perché una strada alternativa fisica può non bastare?</b></summary>
Perché i router devono anche avere una rotta che usi quella strada. Nel caso statico A continua a scegliere B, e B non ha nessuna alternativa configurata.
</details>

## Distance Vector: distanze dai vicini

### ✅ Dal messaggio alla rotta

Un **vicino** è un router raggiungibile direttamente, con un collegamento che arriva a lui senza passare da altri router. Nel **Distance Vector** ogni router manda ai propri vicini una lista di **destinazioni con il costo che pensa di avere per raggiungerle**. Non manda una mappa completa. Per esempio, B può dire ad A: «io raggiungo `192.168.30.0/24` con costo 2».

Ecco come A costruisce la propria rotta **prima del guasto**. A riceve due annunci e calcola il costo di ciascuno:

| Informazione disponibile ad A | Che cosa ne ricava A |
|---|---|
| C annuncia: «LAN, costo 0»; il collegamento A–C costa 5 | Passando da C: **5 + 0 = 5** |
| B annuncia: «LAN, costo 2»; il collegamento A–B costa 1 | Passando da B: **1 + 2 = 3** |
| A confronta 5 e 3 e preferisce 3 | A inserisce nella tabella **LAN → B, costo 3** |

<iframe src="Allegati/s4-annunci-routing.html?metodo=distance" title="Distance Vector: annunci e calcolo delle distanze" width="100%" height="850" style="border:0;max-width:640px" loading="lazy"></iframe>

🎮 **Prova:** premi «Prossimo passo» e segui i messaggi fino al guasto e alla nuova rotta. Il pallino rappresenta un messaggio di routing. [Apri Distance Vector a pagina intera](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s4-annunci-routing.html?metodo=distance).

<u>Per calcolare il costo passando da un vicino, il router somma il costo del collegamento fino a quel vicino e la distanza che il vicino annuncia.</u>

Il **next hop** è il mittente dell'annuncio che A ha scelto: A sceglie B perché è B a offrirgli il costo 3, quindi consegna a B i pacchetti per la LAN. A non ha bisogno di sapere come B arrivi alla LAN, né che B passi da C: gli basta sapere che B offre quel costo.

✏️ **Completa il calcolo (2 min).** Un altro vicino, D, annuncia la stessa LAN con costo 4, e il collegamento A–D costa 2. Completa la frase «passando da D il costo è …». Poi rispondi: A deve sostituire la rotta di costo 3 che passa da B?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Passando da D il costo è 2 + 4 = 6. No, A non deve sostituire la rotta: con tutti i collegamenti funzionanti, il costo 3 passando da B è minore di 6. L'errore da evitare è confrontare il 4 annunciato da D con il 3 della tabella di A. Sono due distanze misurate da punti diversi: il 4 parte da D, il 3 parte da A.
</details>

<details>
<summary>🃏 <b>Quali dati minimi annuncia B e come trova A il next hop?</b></summary>
B annuncia una destinazione e la distanza da lui. Se l'offerta conviene, A somma il costo del collegamento A–B e sceglie B, cioè il mittente dell'annuncio, come next hop.
</details>

### 🔍 Il guasto e le notizie vecchie

Dopo il guasto B–C, la tabella di A contiene ancora **LAN → B, costo 3**. Questa riga è vera prima del guasto ma ormai è un'informazione vecchia: A sta decidendo con una notizia che non è più valida, finché non ne riceve una nuova.

Nella visualizzazione precedente puoi seguire una sequenza possibile degli annunci. Facciamo un'ipotesi: B non accetta da A l'offerta per una strada che A ha imparato proprio da B.

| Passo | Informazione nuova | Effetto |
|---|---|---|
| 1. B si accorge del guasto | B non può più usare il collegamento con C | B non ha, per ora, nessuna rotta verso la LAN |
| 2. B manda un annuncio ad A | «La LAN da me non è raggiungibile» | A elimina l'offerta di B e sceglie C: **5 + 0 = 5** |
| 3. A manda un annuncio a B | «Ora raggiungo la LAN con costo 5» | B sceglie A: **1 + 5 = 6** |

Ora i pacchetti per la LAN che partono da B seguono il percorso **B → A → C → LAN**. A non passa più da B, quindi i pacchetti non tornano indietro.

⚠️ **Perché abbiamo fatto l'ipotesi iniziale?** Senza questa cautela, B potrebbe dare retta al vecchio annuncio di A, «LAN con costo 3», e calcolare 1 + 3 = 4 passando da A. Ma A raggiunge la LAN proprio passando da B: i pacchetti rimbalzerebbero fra A e B senza arrivare. I protocolli reali hanno meccanismi per limitare questi problemi, ma non basta «avvisare i vicini» per garantire che tutti si aggiornino in modo corretto.

<details>
<summary>🃏 <b>Perché B non può fidarsi della vecchia distanza 3 annunciata da A?</b></summary>
Perché la strada di A passava proprio da B. Se B scegliesse A, i pacchetti tornerebbero a B e formerebbero un ciclo.
</details>

### 🤓 RIP e la protezione dal passaparola circolare

**RIP** è un protocollo Distance Vector descritto nella **RFC 1058**, un documento tecnico della IETF (*Internet Engineering Task Force*, la comunità che sviluppa gli standard di Internet). RIP usa come costo il numero di salti fra router, quindi **i nostri costi 1, 2 e 5 non sono una simulazione fedele di RIP**.

Il «passaparola circolare» è il problema appena visto: due router si rimandano a vicenda un'informazione vecchia. Una protezione si chiama **poison reverse**. Se A raggiunge una destinazione passando da B, A annuncia a B quella destinazione come irraggiungibile, invece di offrirgliela come alternativa. Nel nostro scenario A dice a B: «io non raggiungo la LAN». La simulazione qui sotto usa questa regola. Il poison reverse impedisce il ciclo fra due router descritto qui, ma **non impedisce tutti i cicli possibili in reti più grandi**. Non occorre imparare le configurazioni.

<details>
<summary>🃏 <b>Quale falsa alternativa cerca di impedire il poison reverse?</b></summary>
Impedisce che B scelga A per una destinazione che A raggiunge passando proprio da B. A dice a B: «non usarmi per tornare da te».
</details>

## Link State: mappa dei collegamenti

### ✅ Dagli annunci alla mappa

Nel **Link State** ogni router descrive i propri collegamenti e i loro costi, e manda questa descrizione a tutti gli altri router. Gli annunci vengono **diffusi**: un router che riceve un annuncio lo inoltra ai propri vicini, e così via, finché l'annuncio arriva a tutti i router del dominio. Il **dominio** è la parte di rete che i router considerano insieme, per esempio la rete di un'azienda. Non è la mappa di tutta Internet.

La differenza rispetto a Distance Vector sta nella **notizia**. Prima B diceva ad A: «da me la LAN costa 2». Ora B dice: «sono collegato ad A con costo 1 e a C con costo 2». A raccoglie anche gli annunci degli altri router, ricostruisce la rete e calcola da sé come raggiungere la LAN.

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

<u>Quando tutti i router hanno ricevuto tutti gli annunci, hanno la stessa mappa ma non la stessa tabella.</u> Ogni router calcola i percorsi partendo da sé stesso: A parte da A, B parte da B, quindi i loro next hop possono essere diversi.

✏️ **Correggi il messaggio (2 min).** Uno studente scrive: «Con Link State, B manda a tutti una riga della sua tabella: LAN → C». Riscrivi un annuncio corretto per questo metodo.

<details>
<summary>🃏 <b>Soluzione</b></summary>
«B è collegato ad A con costo 1 e a C con costo 2». Un annuncio Link State descrive i collegamenti di B, non il next hop che B ha scelto verso la LAN. Gli altri router diffondono l'annuncio e lo usano per costruire la mappa.
</details>

<details>
<summary>🃏 <b>Perché una mappa comune non produce tabelle identiche?</b></summary>
Perché ogni router calcola i percorsi partendo da sé stesso. Prima del guasto, per esempio, A sceglie B come next hop verso la LAN, mentre B sceglie C.
</details>

### 🔍 Il guasto cambia la mappa

Quando B e C si accorgono che il loro collegamento è caduto, ciascuno manda un nuovo annuncio. Per esempio B annuncia ora **«ho soltanto il collegamento con A, costo 1»**: rispetto all'annuncio precedente non c'è più il collegamento con C.

Puoi rivedere il guasto negli ultimi passi della visualizzazione Link State qui sopra.

1. A riceve il nuovo annuncio e toglie il collegamento B–C dalla propria mappa.
2. Il percorso A–B–C ora non esiste più. A ricalcola e sceglie il percorso **A–C, costo 5**.
3. B, con la mappa aggiornata, calcola il percorso **B–A–C, costo 1 + 5 = 6**.

A non aspetta che B gli scriva «usa C»: <u>A riceve la notizia di un cambiamento della rete e calcola da solo che cosa fare.</u> Ogni annuncio porta un numero di versione, quindi un router riconosce se un annuncio è nuovo o se lo ha già ricevuto. Così non lo inoltra all'infinito.

⚠️ **E prima che A si sia aggiornato?** B può avere già calcolato «passo da A», mentre A ha ancora nella tabella «passo da B». Un pacchetto per la LAN può allora andare **A → B → A**. Quindi anche con il Link State possono esistere cicli temporanei mentre la rete converge. Anche se l'algoritmo è corretto, i router non aggiornano le tabelle tutti nello stesso istante.

<details>
<summary>🃏 <b>Che cosa riceve A dopo il guasto, e che cosa deve calcolare?</b></summary>
A riceve un annuncio sui collegamenti, per esempio che B non è più collegato a C. Poi calcola da solo il nuovo percorso A–C, di costo 5.
</details>

### 🤓 OSPF nella pratica

**OSPF** è un protocollo Link State usato nelle reti aziendali e descritto nella **RFC 2328**. I router OSPF si scambiano informazioni sullo stato dei collegamenti, e ogni router calcola da sé i propri percorsi a costo minore. Le reti reali possono essere divise in aree, quindi non è vero che «ogni router conosce tutta Internet». Qui basta riconoscere il principio, senza imparare le configurazioni.

<details>
<summary>🃏 <b>Quale metodo usa OSPF e su quale informazione lavora?</b></summary>
Usa il Link State: ogni router calcola i percorsi dalle informazioni sui collegamenti del proprio dominio, non da una mappa di tutta Internet.
</details>

## Confrontare i metodi durante un guasto

### ✅ Informazioni diverse, stessa destinazione

Dopo la caduta di B–C, i tre metodi lavorano con informazioni diverse, ma A deve arrivare alla stessa destinazione, la LAN.

<img src="Allegati/s4-messaggi-routing.svg" alt="Confronto: nel Distance Vector B comunica ad A la distanza 2 dalla LAN e A aggiunge il costo 1 per raggiungere B; nel Link State B annuncia i propri collegamenti A costo 1 e C costo 2, da diffondere per costruire la mappa." width="740">

*Nel Distance Vector il messaggio dice «quanto dista la destinazione»; nel Link State dice «quali collegamenti ho». I pacchetti degli utenti sono un'altra cosa.*

| Aspetto | Statico del nostro caso | Distance Vector | Link State |
|---|---|---|---|
| Da dove arrivano le rotte | Una persona le scrive a mano | Le distanze annunciate dai vicini | Il calcolo di ogni router sulla mappa costruita con gli annunci |
| Notizia dopo il guasto | Nessuno scambio di messaggi | «Da me la LAN non è più raggiungibile» | «Il mio collegamento con C non c'è più» |
| Che cosa fa A | Una persona deve cambiare la configurazione | Confronta le offerte rimaste: passando da C costa 5 | Toglie B–C dalla mappa e ricalcola: passando da C costa 5 |

**I pacchetti degli utenti e i messaggi di routing hanno ruoli diversi.** Un pacchetto diretto al server segue la tabella che il router ha **in quel momento**. Un messaggio di routing serve ad aggiornare le informazioni con cui il router costruisce la tabella. Il messaggio di routing non trasporta il documento che l'utente ha richiesto.

L'aggiornamento automatico ha un costo: i messaggi di routing **occupano banda**, i router devono **conservare le informazioni** ricevute e devono **eseguire calcoli**. Le rotte statiche restano utili per percorsi semplici che cambiano raramente. Il routing dinamico riduce il lavoro manuale quando la rete cresce o cambia spesso.

### 🔍 Convergenza e prova interattiva

La **convergenza** è il processo con cui, dopo un cambiamento della rete, i router aggiornano le proprie informazioni finché le rotte diventano di nuovo coerenti fra loro e smettono di cambiare. La convergenza non è istantanea: servono il tempo per accorgersi del guasto, quello per trasmettere ed elaborare gli aggiornamenti e quello per calcolare le nuove rotte. **Nessuno dei due metodi, Distance Vector o Link State, è sempre più veloce dell'altro**: dipende dal protocollo, dalla rete e dalle impostazioni.

🎮 **Tre sedi, una linea interrotta** — stessi collegamenti, tre metodi. La rete parte già stabile. Puoi interrompere una linea, provare a inviare un pacchetto e consegnare **un aggiornamento alla volta**. I clic mostrano l'ordine degli eventi, non secondi reali.

<iframe src="Allegati/s4-routing-dinamico.html" title="Simulazione del routing fra tre sedi: guasto, aggiornamenti e percorso dei pacchetti" width="100%" height="1250" style="border:0;max-width:760px" loading="lazy"></iframe>

🎮 [Apri l'interazione a pagina intera](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s4-routing-dinamico.html) — link utilizzabile anche da GitHub, dove il riquadro incorporato non compare.

✏️ **Prevedi → osserva → spiega (6 min).**
1. In **Distance Vector**, interrompi B–C e invia subito un pacchetto da A. Prima di consegnare gli aggiornamenti, prevedi dove si fermerà il pacchetto.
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

## 📚 Fonti e risorse

- [RFC 1058, §2 e §2.2](https://www.rfc-editor.org/rfc/rfc1058.html#section-2): principio Distance Vector e problemi del passaparola; §2.2.1 per split horizon e poison reverse. Documento di consultazione, non da studiare integralmente.
- [RFC 2328, §1.1](https://www.rfc-editor.org/rfc/rfc2328.html#section-1.1): panoramica Link State, diffusione degli annunci e calcolo dei percorsi in OSPF; [appendice C.3](https://www.rfc-editor.org/rfc/rfc2328.html#appendix-C.3) per il costo configurabile delle interfacce.
- Foto [Router Cisco 1900 series](https://commons.wikimedia.org/wiki/File:Router_Cisco_1900_series.jpg), **Maraguache**, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), ridimensionata; nessun rapporto con l'azienda immaginaria.
- Schemi e visualizzazioni originali per questa dispensa. Le sequenze sono modelli didattici, non emulazioni complete di RIP o OSPF. Il simulatore finale osserva una sola LAN, con collegamenti bidirezionali, rete inizialmente stabile, rilevamento locale immediato al clic, consegna ordinata dei messaggi e poison reverse nel Distance Vector.

---

⬅️ [S3](./%28STU%29%204DI%20nov-dic%20S3%20-%20Routing%20statico.md) · 🏠 [Indice](../README.md) · [S5](./%28STU%29%204DI%20nov-dic%20S5%20-%20Ripasso%20e%20recupero.md) ➡️

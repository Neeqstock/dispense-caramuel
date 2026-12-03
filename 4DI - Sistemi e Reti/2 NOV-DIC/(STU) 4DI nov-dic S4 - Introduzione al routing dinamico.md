⬅️ [S3](./%28STU%29%204DI%20nov-dic%20S3%20-%20Routing%20statico.md) · 🏠 [Indice](../README.md) · [S5](./%28STU%29%204DI%20nov-dic%20S5%20-%20Ripasso%20e%20recupero.md) ➡️

# Introduzione al routing dinamico

**4DI · Novembre-Dicembre · S4 · Teoria**

⏱️ **Tempo di studio: circa 40 minuti**, comprese le attività brevi. ✅ essenziale: 25 min. 🔍 per capire fino in fondo: 15 min. 🤓 facoltativo. Nessun compito a casa obbligatorio.

> **Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo · 🧪 esempio · ⚠️ errore comune · 🧠 da ricordare · ✏️ da fare · 🃏 flashcard · 🎮 interazione · 🗺️ mappa

## 🗺️ Mappa

<img src="Allegati/4di-nov-dic-s4-introduzione-al-routing-dinamico-mappa-1.svg" alt="Mappa degli argomenti: routing dinamico" width="100%">

## Perché serve il routing dinamico

### ✅ Tre sedi e un collegamento guasto

🧪 Un'azienda ha uffici a **Vigevano (A)**, un magazzino a **Mortara (B)** e i server a **Pavia (C)**. Un PC degli uffici deve raggiungere un server della rete `192.168.30.0/24`, collegata a C. Fra le sedi ci sono tre collegamenti: uno offre un percorso alternativo se un altro si interrompe.

<img src="Allegati/s4-rete-tre-sedi.svg" alt="A, uffici di Vigevano, è collegato a B, magazzino di Mortara, con costo 1 e a C, server di Pavia, con costo 5. B e C sono collegati con costo 2. La rete 192.168.30.0/24 è dietro C." width="740">

*Scenario e costi inventati. Le linee rappresentano collegamenti fra router, non necessariamente singoli cavi stesi fra le città.*

Il **costo** è un numero con cui il sistema confronta i percorsi: qui si sommano i costi dei collegamenti e si preferisce il totale minore. Non sono chilometri né secondi; un costo basso non garantisce maggiore velocità. Per concentrarci sui collegamenti fra sedi, contiamo **0** per il tratto da C alla sua LAN (*Local Area Network*, rete locale).

Da A ci sono due possibilità:

| Percorso verso `192.168.30.0/24` | Calcolo | Costo |
|---|---|---|
| A → C → LAN | 5 + 0 | **5** |
| A → B → C → LAN | 1 + 2 + 0 | **3**, preferito |

Nella tabella di A basta registrare il **prossimo passo** (*next hop*), cioè il vicino a cui consegnare il pacchetto: **B**, non l'intero itinerario. B farà a sua volta la propria scelta.

Alle 10:15 cade B–C. A–B e A–C funzionano ancora. La strada alternativa esiste, ma **chi dice ad A di usarla?**

<img src="Allegati/router-cisco-1900.jpg" alt="Un router Cisco 1900 Series montato in un armadio per apparati di rete; sopra si trova un altro dispositivo." width="560">

*Un router reale in un armadio di rete: il Cisco è l'apparato largo in basso. Nello schema ogni cerchio sostituisce un apparato di questo tipo, non un'intera città. La foto non rappresenta le sedi del caso inventato.*

<details>
<summary>🃏 <b>Perché A preferisce passare da B, pur avendo un collegamento diretto con C?</b></summary>
Perché confronta i costi totali: via B costa 3, mentre direttamente costa 5; meno collegamenti non significa sempre costo minore.
</details>

### ✅ Che cosa manca alle rotte statiche

Supponiamo di avere **solo rotte statiche scritte a mano**, senza rotte di riserva né sistemi automatici di controllo. A contiene «`192.168.30.0/24` → B»; B contiene «`192.168.30.0/24` → C».

1. **B rileva il proprio collegamento guasto** e non può più usarlo.
2. **A vede ancora funzionare A–B**: questo non gli dice nulla sul collegamento remoto B–C.
3. A continua a consegnare i pacchetti a B. B non ha una rotta utilizzabile verso la LAN: **li scarta**, pur esistendo il collegamento A–C.

⚠️ Non è vero che «un router statico non si accorge dei guasti»: può rilevare quelli locali. Il limite è che <u>le sole rotte statiche non gli insegnano nuovi percorsi quando cambia la rete</u>. Esistono configurazioni statiche con riserve e controlli: qui le abbiamo escluse per isolare il problema.

Il **routing dinamico** aggiunge uno scambio di informazioni fra router. Un **protocollo di routing** stabilisce quali messaggi scambiare e come usarli per aggiornare le rotte. Vedremo due idee: **Distance Vector**, che scambia distanze verso destinazioni, e **Link State**, che diffonde lo stato dei collegamenti.

✏️ **Trova l'errore (2 min).** «A sa subito che B–C è rotto perché è vicino a B». Correggi la frase distinguendo ciò che A osserva da ciò che deve apprendere.

<details>
<summary>🃏 <b>Soluzione</b></summary>
A osserva che A–B funziona; per conoscere il guasto B–C deve ricevere un'informazione che lo riguardi. Essere vicino a B non significa vedere tutti i suoi collegamenti.
</details>

<details>
<summary>🃏 <b>Perché una strada alternativa fisica può non bastare?</b></summary>
Perché i router devono anche avere rotte che la usino: nel caso statico A continua a scegliere B e B non ha un'alternativa configurata.
</details>

## Distance Vector: distanze dai vicini

### ✅ Dal messaggio alla rotta

Un **vicino** è un router raggiungibile direttamente su un collegamento. Nel **Distance Vector** ogni router comunica ai vicini una lista di **destinazioni e costi stimati**. Non manda una mappa completa: per la nostra LAN, B può dire ad A «raggiungo `192.168.30.0/24` con costo 2».

Ecco come A costruisce una rotta **prima del guasto**:

| Informazione disponibile ad A | Che cosa ne ricava A |
|---|---|
| C annuncia: «LAN, costo 0»; A–C costa 5 | Passando da C: **5 + 0 = 5** |
| B annuncia: «LAN, costo 2»; A–B costa 1 | Passando da B: **1 + 2 = 3** |
| Fra 5 e 3, preferisce 3 | Installa **LAN → B, costo 3** |

<u>Costo via un vicino = costo per raggiungere il vicino + distanza che quel vicino annuncia.</u>

Il **next hop è il mittente dell'annuncio scelto**: A sceglie B perché è B a offrirgli quel costo. Non serve che B gli invii anche «passa dal mio vicino C»: A non può saltare B e raggiungere C attraverso il collegamento B–C.

<img src="Allegati/s4-messaggi-routing.svg" alt="Confronto: nel Distance Vector B comunica ad A la distanza 2 dalla LAN e A aggiunge il costo 1 per arrivare a B; nel Link State B annuncia i propri collegamenti A costo 1 e C costo 2, da diffondere per costruire la mappa." width="740">

*Il contenuto dei messaggi cambia: «quanto dista la destinazione» oppure «quali collegamenti ho». I pacchetti degli utenti sono un'altra cosa.*

✏️ **Completa il calcolo (2 min).** Un vicino D annuncia la stessa LAN con costo 4; A–D costa 2. Completa «via D costa …». A dovrebbe sostituire la rotta di costo 3 via B?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Via D costa 2 + 4 = 6. No: con collegamenti tutti funzionanti, 3 via B è minore di 6 via D. Confrontare soltanto il 4 annunciato con il 3 della tabella mescolerebbe due distanze misurate da punti diversi.
</details>

<details>
<summary>🃏 <b>Quali dati minimi annuncia B e come trova A il next hop?</b></summary>
B annuncia destinazione e distanza; se l'offerta conviene, A aggiunge il costo A–B e sceglie B, il mittente, come next hop.
</details>

### 🔍 Il guasto e le notizie vecchie

Dopo il guasto B–C, A può conservare per un po' **LAN → B, costo 3**. Non è diventato stupido: sta decidendo con una notizia vecchia. Per capire una possibile sequenza, supponiamo che B non consideri valida una strada che A aveva imparato proprio da B.

| Passo | Informazione nuova | Effetto |
|---|---|---|
| 1. B rileva il guasto | Non può più usare C | B non ha temporaneamente una rotta verso la LAN |
| 2. B aggiorna A | «LAN non raggiungibile da me» | A elimina l'offerta di B e sceglie C: **5 + 0 = 5** |
| 3. A aggiorna B | «Ora raggiungo la LAN con costo 5» | B sceglie A: **1 + 5 = 6** |

Ora i pacchetti partiti da B seguono **B → A → C → LAN**. A non passa più da B, quindi non c'è un giro senza uscita.

⚠️ **Perché la precisazione iniziale?** Senza cautele B potrebbe credere alla vecchia offerta di A, anche se A stava passando proprio da B: i pacchetti rimbalzerebbero fra i due. I protocolli reali hanno meccanismi per limitare questi problemi; non basta dire «si avvisano» per garantire un aggiornamento corretto.

<details>
<summary>🃏 <b>Perché B non può fidarsi della vecchia distanza 3 annunciata da A?</b></summary>
Perché quella strada passava da B stesso: scegliere A riporterebbe i pacchetti a B, formando un ciclo.
</details>

### 🤓 RIP e la protezione dal passaparola circolare

**RIP**, *Routing Information Protocol*, è un protocollo Distance Vector descritto nella **RFC 1058**, un documento tecnico della IETF (*Internet Engineering Task Force*, comunità che sviluppa gli standard di Internet). RIP usa il numero di salti fra router come metrica: **i nostri costi 1, 2 e 5 non sono una simulazione fedele di RIP**.

Una protezione si chiama **poison reverse**: se A raggiunge una destinazione passando da B, ad A conviene annunciarla a B come irraggiungibile, non offrirgliela come alternativa. La simulazione sotto usa questa regola. Blocca il ciclo fra due router descritto qui, **non tutti i cicli possibili in reti più grandi**. Non occorre imparare configurazioni.

<details>
<summary>🃏 <b>Quale falsa alternativa cerca di impedire il poison reverse?</b></summary>
Impedisce che B scelga A per una destinazione che A raggiungeva passando proprio da B: «non usare me per tornare da te».
</details>

## Link State: mappa dei collegamenti

### ✅ Dagli annunci alla mappa

Nel **Link State**, ogni router descrive i propri collegamenti e i loro costi. Gli annunci vengono **diffusi**: un router li riceve e li inoltra agli altri vicini, finché raggiungono il dominio considerato, cioè la parte di rete gestita insieme. Non è la mappa di tutta Internet.

Prima del guasto, gli annunci del nostro esempio sono:

| Chi origina l'annuncio | Contenuto sui collegamenti fra router |
|---|---|
| A | «Sono collegato a B, costo 1, e a C, costo 5» |
| B | «Sono collegato ad A, costo 1, e a C, costo 2» |
| C | «Sono collegato ad A, costo 5, e a B, costo 2» |

Per raggiungere la LAN serve anche sapere **dove si trova la rete**: nel modello C ne annuncia il collegamento locale, contato a costo 0.

Ogni router esegue quindi tre operazioni:

1. **Raccoglie gli annunci** e ricostruisce router, collegamenti e reti.
2. **Calcola i percorsi dalla propria posizione**. A confronta A–C, costo 5, e A–B–C, costo 3.
3. **Ricava il primo passo** e aggiorna la propria tabella: per A, LAN → B.

<u>A sincronizzazione avvenuta, i router hanno la stessa mappa del dominio, non la stessa tabella.</u> A parte da A, B parte da B: è normale che i loro next hop siano diversi.

✏️ **Correggi il messaggio (2 min).** Uno studente scrive: «Con Link State B invia a tutti la riga della sua tabella: LAN → C». Riscrivi un annuncio coerente con questo metodo.

<details>
<summary>🃏 <b>Soluzione</b></summary>
«B è collegato ad A con costo 1 e a C con costo 2». L'annuncio descrive collegamenti, non una scelta di next hop verso la LAN. Gli altri lo diffondono e lo usano per costruire la mappa.
</details>

<details>
<summary>🃏 <b>Perché una mappa comune non produce tabelle identiche?</b></summary>
Perché ogni router calcola partendo da sé: prima del guasto A sceglie B verso la LAN, mentre B sceglie C.
</details>

### 🔍 Il guasto cambia la mappa

Quando B e C rilevano la perdita del loro collegamento, originano nuovi annunci. Per esempio B annuncia ora **«ho soltanto A, costo 1»**: rispetto all'annuncio precedente manca C.

1. A riceve la nuova informazione e toglie B–C dalla propria mappa.
2. Il percorso A–B–C non esiste più. A ricalcola e sceglie **A–C, costo 5**.
3. B, con la mappa aggiornata, trova **B–A–C, costo 1 + 5 = 6**.

A non aspetta che B gli dica «usa C»: <u>riceve un cambiamento della rete e calcola da sé che cosa farne</u>. Gli annunci hanno identificatori di versione: un router distingue quelli nuovi da quelli già ricevuti, evitando di diffondere lo stesso messaggio all'infinito.

⚠️ **E prima che A sia aggiornato?** B può avere già calcolato «passa da A», mentre A conserva «passa da B»: un pacchetto può girare **A → B → A**. Anche con Link State possono esserci cicli temporanei durante la convergenza; avere un algoritmo corretto non significa che tutti aggiornino le tabelle insieme.

<details>
<summary>🃏 <b>Che cosa riceve A dopo il guasto, e che cosa deve calcolare?</b></summary>
Riceve un aggiornamento sui collegamenti, per esempio che B non è più collegato a C, e calcola da sé il nuovo percorso A–C di costo 5.
</details>

### 🤓 OSPF nella pratica

**OSPF**, *Open Shortest Path First*, è un protocollo Link State usato nelle reti aziendali e descritto nella **RFC 2328**. Organizza e diffonde le informazioni di stato e permette a ogni router di calcolare i propri percorsi minimi. Le reti reali possono essere divise in aree: «ogni router conosce tutta Internet» sarebbe falso. Qui basta riconoscere il principio, senza configurazioni.

<details>
<summary>🃏 <b>Quale metodo usa OSPF e su quale informazione lavora?</b></summary>
Usa Link State: calcola i percorsi dalle informazioni sui collegamenti del dominio considerato, non da una mappa di tutta Internet.
</details>

## Confrontare i metodi durante un guasto

### ✅ Informazioni diverse, stessa destinazione

| Aspetto | Statico del nostro caso | Distance Vector | Link State |
|---|---|---|---|
| Da dove arrivano le rotte | Configurazione manuale | Distanze annunciate dai vicini | Calcolo sulla mappa ricostruita dagli annunci |
| Notizia dopo il guasto | Nessuno scambio previsto | «Da me la LAN non è più raggiungibile» | «Il mio collegamento con C non c'è più» |
| Come cambia A | Serve un intervento | Confronta le offerte rimaste: via C costa 5 | Elimina B–C dalla mappa e ricalcola: via C costa 5 |

**Pacchetti degli utenti e messaggi di routing hanno ruoli diversi.** Un pacchetto per il server segue la tabella disponibile **in quel momento**. Un messaggio di routing serve ad aggiornare le informazioni con cui il router costruisce quella tabella: non trasporta il documento richiesto dall'utente.

L'automatismo ha un prezzo: **messaggi che occupano banda, informazioni da conservare e calcoli da eseguire**. Le rotte statiche restano utili per percorsi semplici e stabili; il routing dinamico riduce il lavoro manuale quando la rete cresce o cambia.

### 🔍 Convergenza e prova interattiva

La **convergenza** è il processo con cui, dopo un cambiamento, le informazioni si aggiornano e le rotte si stabilizzano in modo coerente. Non è istantanea: servono rilevamento del guasto, trasmissione ed elaborazione degli aggiornamenti e calcolo delle nuove rotte. **Non c'è un vincitore sempre più veloce** fra Distance Vector e Link State: dipende dal protocollo, dalla rete e dalle impostazioni.

🎮 **Tre sedi, una linea interrotta** — stessi collegamenti, tre metodi. La rete parte già stabile; puoi interrompere una linea, provare un pacchetto e consegnare **un aggiornamento alla volta**. I clic mostrano l'ordine degli eventi, non secondi reali.

<iframe src="Allegati/s4-routing-dinamico.html" title="Simulazione del routing fra tre sedi: guasto, aggiornamenti e percorso dei pacchetti" width="100%" height="1250" style="border:0;max-width:760px" loading="lazy"></iframe>

🎮 [Apri l'interazione a pagina intera](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s4-routing-dinamico.html) — link utilizzabile anche da GitHub, dove il riquadro incorporato non compare.

✏️ **Prevedi → osserva → spiega (6 min).**
1. In **Distance Vector**, interrompi B–C e prova subito un pacchetto da A. Prima di consegnare aggiornamenti, prevedi dove si fermerà.
2. Consegna un messaggio alla volta: quale notizia fa cambiare la tabella di A? E perché B finisce con costo 6?
3. Ripeti in **Link State** e poi in **Statico**. Confronta il contenuto dei messaggi, non il numero dei clic.

<details>
<summary>🃏 <b>Soluzione</b></summary>
In Distance Vector, subito dopo il guasto A sceglie ancora B, ma B non ha una rotta utilizzabile e il pacchetto si ferma lì. Il messaggio B → A annuncia la LAN irraggiungibile; A sceglie C con costo 5 e annuncia questa distanza a B, che somma 1 + 5 = 6. In Link State B calcola subito la strada via A: finché A non si aggiorna, il pacchetto può fare A → B → A. Ricevuto il nuovo annuncio di B, A rimuove B–C dalla mappa e sceglie C. Nello statico non arriva alcun aggiornamento: A continua a scegliere B, dove il pacchetto viene scartato. I clic non misurano la velocità dei protocolli.
</details>

✏️ **Cambia il guasto (2 min).** Ora interrompi **A–B**, non B–C. Quale differenza c'è per A? In Distance Vector o Link State deve aspettare che B gli racconti il guasto prima di poter scegliere C?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Il guasto è locale ad A: dopo averlo rilevato può smettere di usare B senza aspettarne un messaggio. Con le informazioni già disponibili, nel modello dinamico sceglie C, costo 5. Nello statico senza riserva A perde l'unica rotta configurata verso la LAN. Rilevare un guasto e conoscere un'alternativa sono due cose diverse.
</details>

<details>
<summary>🃏 <b>Perché un pacchetto può perdersi anche con il routing dinamico?</b></summary>
Perché può viaggiare durante la convergenza, quando una tabella usa ancora informazioni vecchie: A manda a B prima di sapere che B–C è caduto.
</details>

## 🎮 Mettiti alla prova

[**Operazione Next Hop**](./Operazione%20Next%20Hop.html) · [Apri su GitHub Pages](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Operazione%20Next%20Hop.html)

Metti alla prova le tue scelte di instradamento: completa le rotte e verifica se i pacchetti arrivano a destinazione.

## 📚 Fonti e risorse

- [RFC 1058, §2 e §2.2](https://www.rfc-editor.org/rfc/rfc1058.html#section-2): principio Distance Vector e problemi del passaparola; §2.2.1 per split horizon e poison reverse. Documento di consultazione, non da studiare integralmente.
- [RFC 2328, §1.1](https://www.rfc-editor.org/rfc/rfc2328.html#section-1.1): panoramica Link State, diffusione degli annunci e calcolo dei percorsi in OSPF.
- Foto [Router Cisco 1900 series](https://commons.wikimedia.org/wiki/File:Router_Cisco_1900_series.jpg), **Maraguache**, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), ridimensionata; nessun rapporto con l'azienda immaginaria.
- Schemi originali per questa dispensa. L'interazione è un modello didattico, non un'emulazione di RIP o OSPF: una sola LAN osservata, collegamenti bidirezionali, rete inizialmente stabile, rilevamento locale immediato al clic, consegna ordinata dei messaggi e poison reverse nel Distance Vector.

---

⬅️ [S3](./%28STU%29%204DI%20nov-dic%20S3%20-%20Routing%20statico.md) · 🏠 [Indice](../README.md) · [S5](./%28STU%29%204DI%20nov-dic%20S5%20-%20Ripasso%20e%20recupero.md) ➡️

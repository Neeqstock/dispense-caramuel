⬅️ [S3](./%28STU%29%204DI%20nov-dic%20S3%20-%20Routing%20statico.md) · 🏠 [Indice](../README.md) · [S5](./%28STU%29%204DI%20nov-dic%20S5%20-%20Ripasso%20e%20recupero.md) ➡️

# Introduzione al routing dinamico

**4DI · Novembre-Dicembre · S4 · Teoria**

⏱️ **Tempo di studio: circa 35 minuti.** ✅ essenziale: 20 min. 🔍 per il voto alto: 10 min. 🤓 si può saltare. Nessun compito a casa obbligatorio.

> **Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo · 📜 storia · 🧪 esempio · ⚠️ errore comune · 🧠 da ricordare · ✏️ da fare · 🃏 flashcard · 🔧 In laboratorio · 🗺️ mappa

## 🗺️ Mappa

<img src="Allegati/4di-nov-dic-s4-introduzione-al-routing-dinamico-mappa-1.svg" alt="Mappa mentale: 🗺️ Routing dinamico" width="100%">

## Perché serve il routing dinamico

In S2 e S3 hai visto una tabella con le destinazioni e le direzioni da seguire. Un **collegamento** è il tratto diretto fra due router, per esempio un cavo. Se un collegamento lungo il percorso si rompe, una rotta scritta a mano non trova da sola una strada alternativa. In una rete con molti router, mantenere tutte le tabelle a mano diventa lento e facile da sbagliare.

Il **routing dinamico** permette ai router di scambiarsi informazioni e aggiornare le proprie tabelle. Un **protocollo** è un insieme di regole che stabilisce come comunicano due apparati, come le regole di una telefonata. La domanda è: <u>che informazioni si scambiano?</u> Ci sono due idee: *Distance Vector* (distanze e direzioni comunicate dai vicini) e *Link State* (informazioni sui collegamenti usate per ricostruire una mappa).

I protocolli dinamici possono aiutare una rete a reagire ai guasti, ma non lo fanno all'istante: rilevare il guasto e aggiornare le tabelle richiede tempo.

### ✅ Una tabella statica non si aggiorna da sola

Nel routing statico la tabella è scritta a mano: rete di destinazione, prefisso, prossimo passo (S2 e S3). Se un collegamento lungo il percorso cade, la tabella non calcola da sola una strada alternativa.

🧪 *Come una cartina di carta: se un ponte crolla, la cartina continua a indicarlo.*

⚠️ Un errore comune: pensare che il router «si accorga» da solo. Con la tabella statica no: nessuno aggiorna la riga.

<details>
<summary>🃏 <b>Che cosa fa una tabella statica quando un collegamento cade?</b></summary>
Continua a indicare la strada rotta, e i pacchetti non arrivano a destinazione.
</details>

### ✅ Routing dinamico: i router si scambiano aggiornamenti

I router usano un protocollo per scambiarsi informazioni e aggiornare le proprie tabelle.

🧪 *Anna chiede a Luca: «Come si va a Torino?». Luca risponde: «Io ci vado in due ore». Anna non ha la carta, ma ha una notizia. Il routing dinamico funziona così.*

<details>
<summary>🃏 <b>Che cos'è un protocollo di routing?</b></summary>
Un insieme di regole con cui i router si scambiano informazioni per aggiornare le tabelle.
</details>

✏️ **Prevedi (2 min).** Tre router in fila: A, B, C. Il collegamento fra B e C cade. Con una tabella statica che porta da A a C passando da B, che cosa succede ai pacchetti? Scrivi una frase prima di continuare.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Una possibile frase: «A continua a consegnare i pacchetti a B, ma B non può inoltrarli a C perché il collegamento B–C è interrotto». Controlla che la risposta dica che C non viene raggiunto: in questa rete in fila non esiste un percorso alternativo.
</details>

## Distance Vector: distanze dai vicini

**Costo**: un numero usato per confrontare percorsi; in questo esempio i valori sono inventati. Un costo più basso è preferibile, ma non significa per forza una velocità maggiore.

**Distance Vector** (vettore di distanze): ogni router conosce i collegamenti diretti e scambia con i **vicini** (i router collegati direttamente) informazioni sulle destinazioni raggiungibili, sul costo e sul vicino da usare. Il ragionamento unisce **distanza e direzione**: quanto costa il percorso, e da quale vicino passare.

🧪 **Esempio.** A è collegato a B con costo 1. B comunica che per arrivare a C il costo è 2. A calcola il costo del percorso via B: `1 + 2 = 3`. Non ha ricevuto una mappa: ha ricevuto da B una distanza e un'indicazione di direzione.

### ✅ Il principio

- Ogni router comunica ai vicini le destinazioni che conosce, il costo stimato e il vicino da usare.
- Per valutare una strada annunciata da un vicino, il router aggiunge il costo del collegamento che lo raggiunge.
- Fra le strade disponibili sceglie quella con il costo minore; gli scambi si ripetono quando cambiano le informazioni.

<u>Distance Vector: ogni router sceglie usando le distanze che apprende dai vicini.</u>

<details>
<summary>🃏 <b>Che cosa si scambiano due router Distance Vector?</b></summary>
Le proprie tabelle di distanze, con la direzione da seguire. *Esempio: «verso C, distanza 3, passo da B».*
</details>

### 🔍 Notizie vecchie

La notizia viaggia di vicino in vicino e ci mette tempo. Un router può continuare a usare una strada che non esiste più finché non riceve un aggiornamento. Per questo il Distance Vector può basarsi temporaneamente su informazioni vecchie.

<details>
<summary>🃏 <b>Perché un router Distance Vector può avere notizie vecchie?</b></summary>
Perché ogni informazione passa di vicino in vicino, e ci mette tempo ad arrivare.
</details>

✏️ **Spiega in una frase (2 min).** Perché, con il passaparola, una strada caduta può restare nelle tabelle anche dopo che è caduta?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Una possibile frase: «L'aggiornamento passa da un vicino all'altro e richiede tempo: finché non lo riceve, un router può continuare a usare la vecchia informazione». Controlla che la risposta distingua il momento del guasto dal momento in cui il router ne viene informato.
</details>

### 🤓 Il primo routing di ARPANET

📜 **ARPANET** è una delle prime reti di computer, avviata nel 1969. All'inizio usava un metodo di instradamento basato sulle distanze; nel 1979 passò a un metodo che permetteva ai router di calcolare i percorsi usando la mappa dei collegamenti.

**RIP** (*Routing Information Protocol*) è un esempio di protocollo Distance Vector. La **RFC 1058** (*Request for Comments*, documento tecnico che descrive RIP) ne specifica il funzionamento. Lo nominiamo soltanto: non lo configuriamo.

## Link State: mappa dei collegamenti

**Link State** (stato dei collegamenti): i router si scambiano informazioni sui collegamenti direttamente connessi e sul loro **costo**. Con queste informazioni, ogni router ricostruisce la mappa della rete e calcola il proprio percorso.

🧪 *È come avere la stessa mappa stradale: ciascuno la consulta per calcolare il proprio percorso.*

### ✅ Il principio

- Ogni router annuncia ai vicini i propri collegamenti e i relativi costi; gli annunci vengono diffusi nella rete.
- Ogni router usa gli annunci ricevuti per ricostruire la mappa dei collegamenti.
- Ogni router calcola da sé il percorso migliore sulla mappa e aggiorna la propria tabella.

<u>I router ricostruiscono la stessa mappa, ma calcolano ciascuno la propria tabella.</u>

<details>
<summary>🃏 <b>Che cosa conosce un router Link State che un Distance Vector non conosce?</b></summary>
La mappa dei collegamenti della rete in esame; poi calcola la propria tabella usando quella mappa.
</details>

### 🔍 Aggiornamenti e convergenza

Quando un collegamento cambia, il router che lo rileva invia un aggiornamento. Gli altri aggiornano la mappa e ricalcolano i propri percorsi. L'aggiornamento non arriva a tutti nello stesso istante.

**Convergenza**: il processo — e il tempo necessario — perché gli aggiornamenti arrivino e le tabelle di routing si stabilizzino dopo un cambiamento. Le tabelle dei router non diventano uguali: ciascuna indica le direzioni utili da quel router.

🧠 <u>Distance Vector: imparo le distanze dai vicini. Link State: ricostruisco la mappa e calcolo il percorso.</u>

<details>
<summary>🃏 <b>Che cos'è la convergenza?</b></summary>
Il periodo necessario perché gli aggiornamenti arrivino e le tabelle di routing si stabilizzino dopo un cambiamento.
</details>

La mappa descrive solo i router e i collegamenti della rete in esame, non tutta Internet.

### 🤓 OSPF, in una riga

**OSPF** (*Open Shortest Path First*) è un esempio di protocollo Link State, usato anche nelle reti aziendali. La **RFC 2328** (documento tecnico che descrive OSPF) ne specifica il funzionamento. Lo nominiamo soltanto: non lo configuriamo.

<details>
<summary>🃏 <b>Quale protocollo Link State compare in 🤓?</b></summary>
OSPF, descritto nella RFC 2328.
</details>

✏️ **Disegna la mappa (5 min).** Disegna i router A, B e C collegati in fila (A–B costo 1, B–C costo 2). Scrivi gli annunci dei collegamenti e poi traccia il percorso da A a C. La mappa dei collegamenti è la stessa; le tabelle di A, B e C indicano direzioni diverse.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Il disegno è <code>A —(1)— B —(2)— C</code>. A annuncia il collegamento con B, costo 1; B annuncia quelli con A, costo 1, e con C, costo 2; C annuncia quello con B, costo 2. Dopo la diffusione degli annunci, tutti ricostruiscono questi due collegamenti. Il percorso da A a C è <code>A → B → C</code>, costo <code>1 + 2 = 3</code>. Controlla che non compaia un collegamento diretto A–C: A sceglie B come prossimo passo verso C, mentre B raggiunge direttamente C.
</details>

## Confrontare Distance Vector e Link State

### ✅ Due modi a confronto

| Aspetto | Distance Vector | Link State |
|---|---|---|
| **Che cosa comunica** | destinazioni, costi e vicino da usare | i collegamenti direttamente connessi e i loro costi |
| **Che informazioni usa** | collegamenti diretti e distanze comunicate dai vicini | la mappa ricostruita dagli annunci |
| **Come decide** | confronta i costi dei percorsi annunciati dai vicini | calcola il percorso sulla mappa |
| **Dopo un guasto** | gli aggiornamenti passano da un router al successivo | l'aggiornamento viene diffuso e i router ricalcolano |
| **Possibile difficoltà** | può usare temporaneamente informazioni vecchie | può avere una mappa incompleta finché non arrivano gli aggiornamenti |

<u>Distance Vector sceglie in base alle distanze ricevute; Link State calcola il percorso sulla mappa.</u>

### 🔍 Triangolo A-B-C

Valori inventati: collegamento A–B di costo 1, B–C di costo 2, A–C di costo 5. A vuole raggiungere C.

- Percorso diretto A → C: costo 5.
- Percorso via B: 1 + 2 = 3. A sceglie via B.

Poi cade il collegamento B–C.

- **Link State:** A riceve l'annuncio, ricalcola sulla mappa e sceglie il percorso diretto, costo 5.
- **Distance Vector:** A può continuare per un po' a usare l'informazione «C via B, costo 3». Quando l'aggiornamento sulla caduta arriva e le tabelle si stabilizzano, A sceglie la strada diretta, costo 5.

🧠 <u>La strada finale può essere la stessa; cambia il modo e il tempo con cui ciascun router aggiorna le proprie informazioni.</u>

✏️ **Prevedi (3 min).** Stesso triangolo, ma cade il collegamento A–B invece di B–C. Quale percorso sceglie A, con ciascun principio? Scrivi la risposta prima di rileggere la sezione.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Dopo il rilevamento del guasto e la convergenza, con entrambi i principi A sceglie il collegamento diretto <code>A → C</code>, costo 5: il percorso di costo 3 via B non è più utilizzabile. Con Distance Vector A confronta le distanze disponibili; con Link State elimina A–B dalla mappa e ricalcola. Qui il guasto riguarda un collegamento di A stesso, non un tratto lontano: A può rilevarlo localmente, senza aspettare che B glielo racconti.
</details>

✏️ **Confronta (3 min).** Dopo la caduta di B–C, confronta le informazioni che ricevono i router Distance Vector e Link State e spiega come possono restare temporaneamente dati non aggiornati. Entrambi devono convergere: da che cosa può dipendere il tempo necessario?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Con Distance Vector i router ricevono dai vicini aggiornamenti sulle destinazioni e sui costi: A può usare ancora il vecchio costo 3 via B finché quell'informazione non viene aggiornata. Con Link State ricevono un annuncio sul collegamento B–C interrotto: finché non arriva, la mappa può ancora contenerlo. Il tempo dipende dal rilevamento del guasto, dalla frequenza e dalla propagazione degli aggiornamenti e dal tempo di calcolo. Controlla che il confronto distingua distanze annunciate e stato dei collegamenti, senza dire che uno dei due metodi è istantaneo.
</details>

⚠️ Attenzione alla parola «distanza»: nel Distance Vector e nel Link State è un costo, non una velocità. Un collegamento a costo basso non è necessariamente un collegamento veloce.

## 📚 Fonti e risorse

- [RFC 1058 - Routing Information Protocol](https://www.rfc-editor.org/rfc/rfc1058): il documento tecnico di RIP. Per consultazione, non va letto per intero.
- [RFC 2328 - OSPF Version 2](https://www.rfc-editor.org/rfc/rfc2328): il documento tecnico di OSPF. Per consultazione.
- McQuillan, Richer e Rosen, *The New Routing Algorithm for the ARPANET*, 1980: la storia del passaggio di ARPANET al routing su mappa, citata nel 🤓.
- IETF (*Internet Engineering Task Force*): il gruppo che sviluppa gli standard tecnici di Internet.

---

⬅️ [S3](./%28STU%29%204DI%20nov-dic%20S3%20-%20Routing%20statico.md) · 🏠 [Indice](../README.md) · [S5](./%28STU%29%204DI%20nov-dic%20S5%20-%20Ripasso%20e%20recupero.md) ➡️

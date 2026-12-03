⬅️ [S2](./%28STU%29%204DI%20nov-dic%20S2%20-%20Router%20e%20tabelle%20di%20routing.md) · 🏠 [Indice](../README.md) · [S4](./%28STU%29%204DI%20nov-dic%20S4%20-%20Introduzione%20al%20routing%20dinamico.md) ➡️

# 🧭 Routing statico

**4DI · Novembre-Dicembre · S3 · Teoria**

⏱️ **Tempo di studio: circa 45 minuti.** ✅ essenziale: 30 min. 🔍 per il voto alto: 15 min. 🤓 si può saltare. Nessun compito obbligatorio a casa.

> **Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo · 📜 storia · 🧪 esempio · ⚠️ errore comune · 🧠 da ricordare · ✏️ da fare · 🃏 flashcard · 🔧 In laboratorio · 🗺️ mappa · 😄 umorismo

> Ti servono: i prefissi di [S5 sett-ott](../1%20SETT-OTT/%28STU%29%204DI%20sett-ott%20S5%20-%20CIDR%20e%20intervalli.md), la S1 (IPv6) e la [S2](./%28STU%29%204DI%20nov-dic%20S2%20-%20Router%20e%20tabelle%20di%20routing.md), di cui qui sotto trovi un ripasso di quattro righe.

> Tutti gli indirizzi di questa dispensa sono **inventati per l'esercizio**, tranne `8.8.8.8` (un indirizzo pubblico usato come destinazione esterna) e le notazioni `0.0.0.0/0` e `::/0`, che sono standard.

## 🗺️ Mappa

<img src="Allegati/4di-nov-dic-s3-routing-statico-mappa-1.svg" alt="Mappa mentale: Routing statico" width="100%">

## Perché scrivere le rotte a mano

### ✅ Una rotta statica la scrive una persona

Immagina una scuola con tre sedi collegate da cavi. Ogni sede ha il suo router. Chi decide da che parte devono andare i pacchetti? Nel **routing statico** lo decide una persona (l'amministratore di rete), che scrive a mano le righe nella tabella di ogni router. Quelle righe si chiamano **rotte statiche**.

Dove le incontri: sul router di casa non scrivi niente, perché di solito la rotta verso Internet la riceve dal provider quando si collega. Le rotte statiche servono quando tocca a te collegare più reti, per esempio le sedi di un'azienda o gli esercizi di Packet Tracer in laboratorio.

**Ripasso di S2, in quattro righe.**
- La **tabella di routing** è l'elenco delle righe di un router. Ogni riga ha: **rete di destinazione**, **prefisso** (quanti bit iniziali sono fissi, per esempio `/27`) e **prossimo passo**.
- Il **prossimo passo** (*next hop*) è l'indirizzo del router vicino a cui consegnare il pacchetto. Non è la destinazione finale.
- Se due righe contengono lo stesso indirizzo, vince quella con il prefisso più lungo, cioè la più specifica.
- La **rotta predefinita** `0.0.0.0/0` è la riga di ultima istanza: vale solo quando nessun'altra riga corrisponde.

<u>Una rotta statica è una riga scritta da una persona: il router non la calcola da solo.</u>

⚙️ **Dove agisce.** Il routing statico vive sul router, fra due reti diverse. Dentro una sede non serve: lì i PC si trovano già grazie allo switch, come visto in S2.

<details><summary>🃏 <b>Che cos'è una rotta statica?</b></summary>
Una riga della tabella di routing scritta a mano, con rete di destinazione, prefisso e prossimo passo.
</details>
<details><summary>🃏 <b>Il prossimo passo è la destinazione finale del pacchetto?</b></summary>
No. È il router vicino a cui si consegna il pacchetto per il tratto successivo.
</details>

## Il problema: collegare tre sedi

### ✅ Le tre sedi e i loro indirizzi

Scena: un PC nella sede A vuole scrivere a un PC nella sede C. Il router A vede la propria sede e il collegamento verso B. La sede C non la vede: gli serve una riga che dica «per arrivare a C, consegna a B».

Lo schema mostra tutto il nostro scenario (valori inventati). Il percorso da A a C passa dal router A, poi dal router B, poi dal router C.

<img src="Allegati/nov-dic-s3-topologia-sedi-abc.svg" width="900" alt="Topologia di tre sedi in fila: sede A, B e C, ciascuna con il suo router, collegati da due reti /30; il router del provider porta a Internet dalla rete della sede A">
Tabella di routing di A:
rete: 192.168.80.32/28      next hop: esci dalla porta, e  manda all'indirizzo 192.168.80.58

ICMP

*Schema 1. Le sedi A, B e C. Ogni sede è una rete; ogni collegamento fra due router è un'altra rete, di tipo `/30`. Il router del provider sta nella rete della sede A e porta a Internet.*

| Tratto              | Rete             | Dal primo all'ultimo indirizzo | Indirizzi dei router                                         |
| ------------------- | ---------------- | ------------------------------ | ------------------------------------------------------------ |
| Sede A (aula)       | 192.168.80.0/27  | .0 → .31                       | router A: .1 (gateway dei PC di A) · router del provider: .2 |
| Collegamento A-B    | 192.168.80.56/30 | .56 → .59                      | A: .57 · B: .58                                              |
| Sede B (server)     | 192.168.80.32/28 | .32 → .47                      | router B: .33                                                |
| Collegamento B-C    | 192.168.80.60/30 | .60 → .63                      | B: .61 · C: .62                                              |
| Sede C (segreteria) | 192.168.80.48/29 | .48 → .55                      | router C: .49                                                |

**Come leggere gli indirizzi abbreviati:** in questa dispensa `.58` significa sempre `192.168.80.58` (sono sottintesi i primi tre gruppi `192.168.80`). Lo stesso vale per `.1`, `.2` e gli altri.

**Perché `/30` fra due router:** un collegamento fra due router ha bisogno di due soli indirizzi, uno per router. Una rete `/30` ha 4 indirizzi (2 elevato a 2 bit liberi): il primo identifica la rete, l'ultimo è il broadcast, restano due indirizzi utili. Esempio: nel collegamento A-B usiamo `.57` per A e `.58` per B, mentre `.56` e `.59` non si assegnano.

Il router del provider (`.2`) sta nella stessa rete della sede A, quindi il router A può raggiungerlo direttamente.

<details><summary>🃏 <b>Quanti indirizzi utili ha un collegamento /30 fra due router?</b></summary>
Due: uno per ogni router. *Esempio: .57 per A e .58 per B; .56 e .59 non si assegnano.*
</details>
<details><summary>🃏 <b>Quanti indirizzi ha una rete /29?</b></summary>
8 indirizzi: con 29 bit fissi restano 3 bit liberi, e 2 elevato a 3 fa 8.
</details>

### ✅ Che cosa vede ogni router
#fatto👍 

Un router ha più **interfacce**: ogni interfaccia è una presa del router con il suo indirizzo, collegata a una rete. Le reti a cui il router è collegato con una sua interfaccia sono **collegate direttamente**: per queste sa già consegnare i pacchetti, senza chiedere aiuto a nessuno. Tutte le altre reti le deve imparare: nel routing statico, ce le scrive una persona.

| Router | Reti collegate direttamente (con il suo indirizzo) | Reti da scrivere a mano |
|---|---|---|
| A | sede A (`.1`) · collegamento A-B (`.57`) | sede B · sede C · collegamento B-C |
| B | sede B (`.33`) · collegamento A-B (`.58`) · collegamento B-C (`.61`) | sede A · sede C |
| C | sede C (`.49`) · collegamento B-C (`.62`) | sede A · sede B · collegamento A-B |

🧠 Totale: **8 rotte statiche** da scrivere per far parlare fra loro tre sedi, e questo senza contare l'uscita verso Internet.

<details><summary>🃏 <b>Che cosa vuol dire «rete collegata direttamente»?</b></summary>
Che il router ha un'interfaccia in quella rete: sa consegnare i pacchetti da solo, senza un altro router. *Esempio: il router A è collegato direttamente alla sede A e al collegamento A-B.*
</details>
<details><summary>🃏 <b>Che reti deve scrivere a mano un router?</b></summary>
Tutte quelle a cui non è collegato direttamente. *Esempio: il router B deve scrivere la sede A e la sede C.*
</details>

## Scrivere la tabella di un router

### ✅ Tre passi, con il router A
#fatto👍 

Per ogni router si fanno questi passi:

1. **Reti collegate direttamente.** Scrivi una riga per ognuna, con prossimo passo «collegata direttamente».
2. **Reti lontane.** Per ogni altra rete, chiediti: «da quale router vicino devo passare?». Il prossimo passo è l'indirizzo di quel vicino **sul collegamento che hai in comune con lui**.
3. **Uscita verso Internet.** Se c'è, aggiungi la rotta predefinita (la vediamo nella sezione dopo).

🧪 **Esempio svolto: il router A.**

| Rete di destinazione             | Prefisso | Prossimo passo         | Perché                                                             |
| -------------------------------- | -------- | ---------------------- | ------------------------------------------------------------------ |
| 192.168.80.0 (sede A)            | /27      | collegata direttamente | passo 1: interfaccia `.1`                                          |
| 192.168.80.56 (collegamento A-B) | /30      | collegata direttamente | passo 1: interfaccia `.57`                                         |
| 192.168.80.32 (sede B)           | /28      | 192.168.80.58          | passo 2: il vicino è B, che sul collegamento A-B ha `.58`          |
| 192.168.80.48 (sede C)           | /29      | 192.168.80.58          | passo 2: per arrivare a C si passa prima da B, quindi sempre `.58` |
| 192.168.80.60 (collegamento B-C) | /30      | 192.168.80.58          | passo 2: anche questa rete sta dietro B                            |
| 0.0.0.0                          | /0       | 192.168.80.2           |                                                                    |



Nota: le ultime tre righe hanno lo **stesso** prossimo passo, perché A ha un solo vicino verso quelle reti. Il prossimo passo è il vicino, non il traguardo.

<u>Per ogni rete lontana, scrivi il vicino da cui passare, preso dal collegamento che hai in comune con lui.</u>

<details><summary>🃏 <b>Quali sono i tre passi per scrivere la tabella di un router?</b></summary>
1) le reti collegate direttamente; 2) per ogni rete lontana, il vicino da cui passare, preso sul collegamento in comune; 3) la rotta predefinita, se c'è un'uscita verso Internet.
</details>
<details><summary>🃏 <b>Perché tre righe del router A hanno lo stesso prossimo passo .58?</b></summary>
Perché verso la sede B, la sede C e il collegamento B-C il router A ha un solo vicino da cui passare: il router B.
</details>

✏️ **Completa la tabella (4 min).** Questa è la tabella del router B. Le prime tre righe sono già scritte. Completa le ultime due: per ciascuna scrivi il prossimo passo e una frase che spiega perché proprio quell'indirizzo.

| Rete di destinazione | Prefisso | Prossimo passo |
|---|---|---|
| 192.168.80.32 (sede B) | /28 | collegata direttamente |
| 192.168.80.56 (collegamento A-B) | /30 | collegata direttamente |
| 192.168.80.60 (collegamento B-C) | /30 | collegata direttamente |
| 192.168.80.0 (sede A) | /27 | ? |
| 192.168.80.48 (sede C) | /29 | ? |

<details>
<summary>🃏 <b>Soluzione</b></summary>
Sede A (<code>192.168.80.0/27</code>): prossimo passo <code>192.168.80.57</code>. Il vicino verso A è il router A e sul collegamento A-B ha <code>.57</code>.<br>
Sede C (<code>192.168.80.48/29</code>): prossimo passo <code>192.168.80.62</code>. Il vicino verso C è il router C e sul collegamento B-C ha <code>.62</code>.<br>
In entrambi i casi si scrive l'indirizzo dell'altro router, non un'interfaccia di B.
</details>

✏️ **Scrivi la tabella di C (5 min).** Applica i tre passi al router C (senza rotta predefinita). Scrivi tutte le righe: rete di destinazione, prefisso, prossimo passo. Quante righe hanno lo stesso prossimo passo?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Passo 1: <code>192.168.80.48/29</code> (sede C) e <code>192.168.80.60/30</code> (collegamento B-C), entrambe «collegata direttamente».<br>
Passo 2: C ha un solo vicino, il router B, che sul collegamento B-C ha <code>.61</code>. Quindi <code>192.168.80.0/27</code> (sede A), <code>192.168.80.32/28</code> (sede B) e <code>192.168.80.56/30</code> (collegamento A-B) hanno tutte prossimo passo <code>192.168.80.61</code>.<br>
Tre righe hanno lo stesso prossimo passo, perché tutto ciò che sta oltre B passa da B.
</details>

### ✅ Il prossimo passo deve stare su un collegamento diretto

Il prossimo passo dev'essere un vicino che il router raggiunge direttamente. Quando le rotte si scrivono a mano nessuno controlla al posto tuo, quindi il controllo lo fai tu, a ogni riga: l'indirizzo che scrivi sta in una rete a cui il router è collegato direttamente?

🧪 **Esempio.** Il router A è collegato direttamente alla sede A (`192.168.80.0/27`) e al collegamento A-B (`192.168.80.56/30`).
- `192.168.80.58` sta nel collegamento A-B: il controllo passa, quindi A può usarlo come prossimo passo.
- `192.168.80.62` sta nel collegamento B-C: A non è collegato a quella rete, quindi non può usarlo.

⚠️ **Errore comune.** Scrivere come prossimo passo l'indirizzo del proprio router (per A, `.57`) oppure un indirizzo di un router lontano. Il prossimo passo è sempre il vicino dall'altra parte del collegamento.

<details><summary>🃏 <b>Quando un prossimo passo è valido?</b></summary>
Quando sta in una rete a cui il router è collegato direttamente. *Esempio: A è collegato al collegamento .56/30, quindi può usare .58.*
</details>
<details><summary>🃏 <b>Che cosa succede se il prossimo passo sta in una rete che il router non vede?</b></summary>
Il router non può usare quella rotta, perché il vicino indicato non è raggiungibile direttamente. *Esempio: A non può usare .62 come vicino.*
</details>

✏️ **Trova l'errore (3 min).** Sul router A c'è questa riga: rete `192.168.80.48`, prefisso `/29`, prossimo passo `192.168.80.62`. Spiega in una frase quale controllo fallisce e perché, poi scrivi la riga corretta.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Il controllo fallisce perché <code>192.168.80.62</code> appartiene al collegamento B-C (<code>192.168.80.60/30</code>), a cui A non è collegato direttamente. La riga corretta mantiene la destinazione <code>192.168.80.48/29</code> e usa come prossimo passo <code>192.168.80.58</code>, il router B sul collegamento A-B.
</details>

## L'uscita verso Internet

### ✅ Rotta predefinita: gateway del PC e router A

Finora le tabelle conoscono solo le tre sedi. Ma un PC può scrivere a `8.8.8.8` (un indirizzo pubblico reale), e in Internet le reti sono milioni: nessuno può scrivere una riga per ognuna. Basta una riga di riserva, la **rotta predefinita** `0.0.0.0/0`: il prefisso zero non fissa nessun bit, quindi contiene tutti gli indirizzi IPv4. In IPv6 la stessa riga si scrive `::/0`.

Anche il tuo PC ha la sua versione: il **gateway predefinito**, cioè il router a cui consegna tutto ciò che sta fuori dalla propria rete. Puoi vederlo sul tuo dispositivo:
- **Windows:** `ipconfig` nel terminale, voce «Gateway predefinito» (oppure Impostazioni → Rete e Internet → Wi-Fi o Ethernet → Proprietà).
- **Linux:** `ip route`; cerca la riga che inizia con `default via`.
- **macOS:** `route -n get default`; cerca il valore `gateway`.
- **Smartphone:** Impostazioni → Wi-Fi → tocca la rete a cui sei connesso. Cerca «Gateway» o «Router».

Esempio inventato di quello che può comparire su Linux: `default via 192.168.1.1 dev wlan0`. Si legge: «tutto ciò che non conosco, consegnalo a `192.168.1.1`». Il tuo valore può essere diverso.

🧪 **Nelle tre sedi.** Un PC della sede A manda tutto ciò che sta fuori dalla sede al gateway `192.168.80.1` (router A). Il router A, se non trova una riga più specifica, usa la propria rotta predefinita e consegna al router del provider, `192.168.80.2`. La tabella completa di A diventa:

| Rete di destinazione | Prefisso | Prossimo passo |
|---|---|---|
| 192.168.80.0 (sede A) | /27 | collegata direttamente |
| 192.168.80.56 (collegamento A-B) | /30 | collegata direttamente |
| 192.168.80.32 (sede B) | /28 | 192.168.80.58 |
| 192.168.80.48 (sede C) | /29 | 192.168.80.58 |
| 192.168.80.60 (collegamento B-C) | /30 | 192.168.80.58 |
| 0.0.0.0 (rotta predefinita) | /0 | 192.168.80.2 |

⚠️ La rotta predefinita **non** è «la rotta per tutto Internet»: è la riga usata solo quando nessun'altra corrisponde. Se due righe contengono l'indirizzo, vince il prefisso più lungo (S2): `/0` è il più corto di tutti, quindi perde sempre il confronto con le altre righe.

<u>La rotta predefinita è la riga di ultima istanza: si usa solo se nessuna riga più specifica corrisponde.</u>

<details><summary>🃏 <b>Come si scrive la rotta predefinita in IPv6?</b></summary>
Con `::/0`: prefisso zero, quindi copre tutti gli indirizzi IPv6.
</details>
<details><summary>🃏 <b>A chi consegna il router A un pacchetto per 8.8.8.8?</b></summary>
Al router del provider, `192.168.80.2`: nessuna riga più specifica corrisponde, quindi vale la rotta predefinita `0.0.0.0/0`.
</details>
<details><summary>🃏 <b>Che cos'è il gateway predefinito di un PC?</b></summary>
Il router a cui il PC consegna tutto ciò che non sta nella propria rete.
</details>

✏️ **Prevedi (3 min).** Usa la tabella completa del router A qui sopra. Prima di guardare la risposta, scrivi per ciascun indirizzo la riga scelta e il prossimo passo: `192.168.80.5`, `192.168.80.40`, `192.168.80.50`, `8.8.8.8`.

<details>
<summary>🃏 <b>Soluzione</b></summary>
<code>192.168.80.5</code>: riga <code>192.168.80.0/27</code>, consegna diretta nella sede A, senza router intermedio.<br>
<code>192.168.80.40</code>: riga <code>192.168.80.32/28</code> (l'intervallo va da .32 a .47), prossimo passo <code>192.168.80.58</code>.<br>
<code>192.168.80.50</code>: riga <code>192.168.80.48/29</code> (da .48 a .55), prossimo passo <code>192.168.80.58</code>.<br>
<code>8.8.8.8</code>: riga <code>0.0.0.0/0</code>, prossimo passo <code>192.168.80.2</code>.<br>
Per le prime tre c'è anche la riga <code>/0</code>, ma vince la più specifica; solo l'ultima destinazione usa <code>/0</code>.
</details>

### 🔍 Anche B e C hanno bisogno di un'uscita

Nella tabella di A c'è la rotta predefinita perché A sta vicino al provider. Il router B invece non conosce nessuna strada verso Internet: un PC della sede B non potrebbe raggiungere `8.8.8.8`. Il router B deve sapere da quale vicino passare per uscire. Così la sua rotta predefinita punta al router A, che a sua volta conosce l'uscita.

✏️ **Uscita da B e da C (3 min).** Scrivi la rotta predefinita che serve al router B e quella che serve al router C perché i loro PC escano verso il provider. Per ciascuna scrivi il prossimo passo e perché.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Router B: <code>0.0.0.0/0</code> con prossimo passo <code>192.168.80.57</code>, cioè il router A sul collegamento A-B: da lì si esce.<br>
Router C: <code>0.0.0.0/0</code> con prossimo passo <code>192.168.80.61</code>, cioè il router B sul collegamento B-C: C ha un solo vicino e da B si arriva ad A e poi al provider.<br>
In entrambi i casi il prossimo passo è il vicino verso l'uscita, mai il provider direttamente: B e C non sono collegati alla sua rete.
</details>

## Verificare che funzioni

### ✅ Ping: un messaggio di prova

**Connettività**: la possibilità che due dispositivi si scambino messaggi.

Il **ping** manda un piccolo messaggio di prova a un indirizzo e aspetta la risposta. Se la risposta torna, la strada esiste nei due sensi. Se non torna, la strada può essere interrotta, ma il ping non dice dove.

🧠 Il ping risponde solo «sì, torna» oppure «nessuna risposta». Per sapere dove si ferma la strada serve il traceroute.

⚠️ **Errore comune.** Il silenzio non sempre vuol dire guasto. Un **firewall** (un filtro che blocca alcuni messaggi) può bloccare il ping anche quando la rete funziona.

<details><summary>🃏 <b>Che cosa ti dice un ping?</b></summary>
Solo se la risposta torna o no. Non dice in quale punto la strada si interrompe.
</details>

### 🔍 Traceroute: dove si ferma la strada

Il **traceroute** elenca i router attraversati, uno dopo l'altro, fino al destinatario. Funziona così: manda messaggi con un **TTL** (*Time To Live*, «tempo di vita»), un numero che ogni router attraversato diminuisce di uno. Il primo messaggio parte con TTL 1: il primo router lo azzera, lo scarta e risponde «tempo scaduto», rivelando il proprio indirizzo. Il secondo parte con TTL 2: risponde il secondo router, e così via. Ogni riga della lista è una risposta.

Il nome del comando dipende dal sistema: Windows usa `tracert`, Linux e macOS usano `traceroute`.

🧪 **Esempio.** Un PC in sede A (`192.168.80.10`) fa traceroute verso un PC in sede C (`192.168.80.50`). Se tutto funziona, la lista è:
1. `192.168.80.1`: router A
2. `192.168.80.58`: router B (l'interfaccia dalla quale ha ricevuto il messaggio)
3. `192.168.80.62`: router C
4. `192.168.80.50`: il PC in sede C

Se la lista si ferma dopo la riga 2, il messaggio con TTL 3 non ha ottenuto risposta: da B in poi qualcosa non va, e nella prossima sezione vediamo che cosa.

### 🔍 Andata e ritorno: servono due strade

Un messaggio e la sua risposta fanno due viaggi: l'**andata** (da A verso C) e il **ritorno** (da C verso A). Ogni router lungo il percorso deve avere una riga per tutti e due i sensi. Per il ping da `192.168.80.10` (sede A) a `192.168.80.50` (sede C):

| Router | Riga per l'andata (verso sede C) | Riga per il ritorno (verso sede A) |
|---|---|---|
| A | `192.168.80.48/29` via `.58` | collegata direttamente |
| B | `192.168.80.48/29` via `.62` | `192.168.80.0/27` via `.57` |
| C | collegata direttamente | `192.168.80.0/27` via `.61` |

Se manca **una sola** di queste righe, il ping non torna, anche se tutte le altre sono giuste.

⚠️ **Errore comune.** Controllare solo la strada di andata e dimenticare il ritorno.

<details><summary>🃏 <b>Perché per un ping servono due strade?</b></summary>
Perché il messaggio va a destinazione e la risposta deve tornare indietro. Ogni router lungo il percorso deve avere una riga per l'andata e una per il ritorno.
</details>

✏️ **Trova il buco (4 min).** Un PC in sede A fa traceroute verso `192.168.80.50`. La lista mostra solo `192.168.80.1` e `192.168.80.58`, poi più nulla. Nello scenario semplificato di questa dispensa, una sola riga manca in una sola tabella. Indica due righe mancanti che spiegherebbero il sintomo (una di andata e una di ritorno): scrivi per ciascuna il router, la rete, il prefisso e il prossimo passo. Poi spiega come capire quale delle due è davvero mancante.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Andata: sul router B manca <code>192.168.80.48/29</code> con prossimo passo <code>192.168.80.62</code>. Il messaggio arriva a B ma non può proseguire verso C.<br>
Ritorno: sul router C manca <code>192.168.80.0/27</code> con prossimo passo <code>192.168.80.61</code>. Il messaggio arriva a C, ma la risposta non sa tornare, quindi la lista si ferma.<br>
Il sintomo è lo stesso, quindi dal solo traceroute non si distingue. Si guardano le tabelle di B e di C, o si prova un traceroute dalla sede C verso la sede A.<br>
In una rete reale anche i firewall possono bloccare le risposte: il traceroute indica dove cercare, non prova da solo quale riga manchi.
</details>

🔧 **In laboratorio:** ping e traceroute si provano in Packet Tracer, sulla stessa topologia. Qui li leggiamo su carta, senza comandi.

## Statico o dinamico

### ✅ Il confronto: chi scrive, chi si adatta

Il **routing dinamico** è l'alternativa allo statico: i router si scambiano da soli le informazioni sulle strade, usando i **protocolli di routing**, cioè insiemi di regole per scambiarsi queste informazioni. Lo vedremo nella S4; qui serve il confronto.

| Caratteristica | Routing statico | Routing dinamico |
|---|---|---|
| Chi scrive la tabella | una persona, riga per riga | il router, con le informazioni dei vicini |
| Aggiungere una sede | si modificano le tabelle di tutti i router | i router lo imparano da soli |
| Se un collegamento cade | serve l'intervento di una persona | i router aggiornano le tabelle da soli |
| Traffico sulla rete | nessun messaggio in più | messaggi di aggiornamento fra router |
| Dove conviene | reti piccole e stabili | reti grandi o che cambiano spesso |

🧠 Il routing statico non è «sbagliato»: con le nostre tre sedi bastano 8 righe, più le rotte predefinite, e i percorsi sono prevedibili. Diventa un problema quando la rete cresce o cambia spesso, perché ogni cambiamento richiede di modificare a mano molte tabelle e un errore passa inosservato: è il motivo per cui esiste il routing dinamico.

<u>Statico: poche rotte stabili, scritte a mano. Dinamico: rete grande o che cambia, tabelle aggiornate dai router.</u>

<details><summary>🃏 <b>Chi scrive la tabella nel routing statico? E nel dinamico?</b></summary>
Nello statico una persona, riga per riga. Nel dinamico il router stesso, con le informazioni che riceve dai vicini.
</details>
<details><summary>🃏 <b>Quando conviene il routing statico?</b></summary>
In reti piccole e stabili: poche rotte, pochi cambiamenti, nessun traffico in più. *Esempio: le tre sedi di questa dispensa.*
</details>
<details><summary>🃏 <b>Che cos'è un protocollo di routing?</b></summary>
Un insieme di regole con cui i router si scambiano informazioni sulle strade, per costruire da soli le tabelle.
</details>

## 📚 Fonti e risorse

- **RFC** (*Request for Comments*): documenti tecnici che descrivono protocolli e standard di Internet.
- **CIDR** (*Classless Inter-Domain Routing*): notazione che indica il prefisso di una rete, come `/24`.
- RFC 4632, notazione dei prefissi CIDR: <https://www.rfc-editor.org/rfc/rfc4632>
- RFC 1812, requisiti per i router IPv4: <https://www.rfc-editor.org/rfc/rfc1812>
- RFC 791, protocollo IP (il campo TTL): <https://www.rfc-editor.org/rfc/rfc791>
- RFC 4291, indirizzamento IPv6: <https://www.rfc-editor.org/rfc/rfc4291>
- Libro di testo: Baldino, Rondano, Spano, Iacobelli, *Internetworking Sistemi e Reti*, Juvenilia Scuola, Unità 5, lezione 1.
- Schema 1 (topologia e tabelle): opera propria, in SVG, con valori inventati.

⬅️ [S2](./%28STU%29%204DI%20nov-dic%20S2%20-%20Router%20e%20tabelle%20di%20routing.md) · 🏠 [Indice](../README.md) · [S4](./%28STU%29%204DI%20nov-dic%20S4%20-%20Introduzione%20al%20routing%20dinamico.md) ➡️

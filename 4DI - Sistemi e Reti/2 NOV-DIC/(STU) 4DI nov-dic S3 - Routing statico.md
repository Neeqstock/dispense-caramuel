⬅️ [S2](./%28STU%29%204DI%20nov-dic%20S2%20-%20Router%20e%20tabelle%20di%20routing.md) · 🏠 [Indice](../README.md) · [S4](./%28STU%29%204DI%20nov-dic%20S4%20-%20Introduzione%20al%20routing%20dinamico.md) ➡️

# 🧭 Routing statico

**4DI · Novembre-Dicembre · S3 · Teoria**

⏱️ **Tempo di studio: circa 45 minuti.** ✅ essenziale: 30 min. 🔍 per il voto alto: 15 min. 🤓 si può saltare. Nessun compito obbligatorio a casa.

> **Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo · 📜 storia · 🧪 esempio · ⚠️ errore comune · 🧠 da ricordare · ✏️ da fare · 🎮 interazione · 🃏 flashcard · 🔧 In laboratorio · 🗺️ mappa · 😄 umorismo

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
- Se due righe contengono lo stesso indirizzo di destinazione, il router sceglie quella con il prefisso più lungo, cioè la più specifica. Esempio: per `192.168.80.40` una riga `/28` batte una riga `/0`.
- La **rotta predefinita** `0.0.0.0/0` è la riga che il router usa per ultima: la applica solo quando nessun'altra riga corrisponde all'indirizzo di destinazione.

<u>Una rotta statica è una riga della tabella scritta da una persona: il router non la calcola da solo e la usa finché qualcuno non la cambia.</u>

<img src="Allegati/router-cisco-2503.jpg" width="520" alt="Un router Cisco 2503 aperto: sono visibili la scheda elettronica, i moduli di memoria, l'alimentatore e i connettori.">

*Un router è un elaboratore, non un semplice passacavo: software e memoria servono anche a conservare e consultare le rotte. Qui un modello storico, aperto; non è l'apparato delle sedi immaginarie.*

⚙️ **Dove agisce.** Il routing statico serve ai router per far passare i pacchetti da una rete a un'altra. Nel nostro caso ogni sede ha una sola LAN, e dentro la LAN i pacchetti viaggiano tramite lo switch, senza bisogno di rotte. Anche un unico edificio, però, può contenere più reti: allora servono dei router e quindi delle rotte.

<details><summary>🃏 <b>Che cos'è una rotta statica?</b></summary>
Una riga della tabella di routing scritta a mano, con rete di destinazione, prefisso e prossimo passo.
</details>
<details><summary>🃏 <b>Il prossimo passo è la destinazione finale del pacchetto?</b></summary>
No. È il router vicino a cui si consegna il pacchetto per il tratto successivo.
</details>

## Il problema: collegare tre sedi

### ✅ Le tre sedi e i loro indirizzi

Scena: un PC nella sede A vuole scrivere a un PC nella sede C. Il router A è collegato direttamente alla propria sede e al collegamento verso B, quindi conosce già queste due reti. La sede C invece non è collegata ad A: il router A non sa da che parte mandare i pacchetti per C. Per questo gli serve una riga che dica, in pratica: «i pacchetti per la sede C vanno consegnati al router B».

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

Un router ha più **interfacce**: sono i suoi punti di collegamento alle reti (una porta fisica, o una connessione logica), e ciascuna ha un proprio indirizzo IP. Le reti raggiunte da un'interfaccia attiva si dicono **collegate direttamente**: il router le conosce già e sa consegnare i pacchetti da solo, senza chiedere aiuto a un altro router. Per le reti remote, cioè quelle che stanno dietro altri router, il router ha invece bisogno di una rotta: nel nostro esempio la scrive una persona.

| Router | Reti collegate direttamente (con il suo indirizzo) | Reti da scrivere a mano |
|---|---|---|
| A | sede A (`.1`) · collegamento A-B (`.57`) | sede B · sede C · collegamento B-C |
| B | sede B (`.33`) · collegamento A-B (`.58`) · collegamento B-C (`.61`) | sede A · sede C |
| C | sede C (`.49`) · collegamento B-C (`.62`) | sede A · sede B · collegamento A-B |

🧠 Nella soluzione che useremo scriviamo **una rotta specifica per ogni rete remota, compresi i collegamenti fra router**. Il router A ne scrive 3, il router B ne scrive 2 e il router C ne scrive 3: in totale 8 rotte statiche, senza contare l'uscita verso Internet. **Questo non è il numero minimo di righe** necessario perché i PC delle tre LAN comunichino: con rotte predefinite o riepiloghi se ne potrebbero scrivere meno. Qui le teniamo tutte separate, così puoi controllarle una per una.

<details><summary>🃏 <b>Che cosa vuol dire «rete collegata direttamente»?</b></summary>
Che il router ha un'interfaccia in quella rete: sa consegnare i pacchetti da solo, senza un altro router. *Esempio: il router A è collegato direttamente alla sede A e al collegamento A-B.*
</details>
<details><summary>🃏 <b>Che reti deve scrivere a mano un router?</b></summary>
Deve prevedere una rotta per le destinazioni remote che vuole raggiungere: può essere specifica, riassunta o predefinita. <i>Nella nostra soluzione B ha rotte specifiche verso le sedi A e C.</i>
</details>

## Scrivere la tabella di un router

### ✅ Tre passi, con il router A
#fatto👍 

Per scrivere la tabella di un router, segui questi tre passi:

1. **Reti collegate direttamente.** Scrivi una riga per ognuna, con prossimo passo «collegata direttamente».
2. **Reti lontane.** Per ogni altra rete, chiediti: «a quale router vicino devo consegnare i pacchetti perché proseguano verso quella rete?». Il prossimo passo da scrivere è l'indirizzo di quel vicino **sul collegamento che il tuo router ha in comune con lui**: il router può consegnare i pacchetti solo a un indirizzo che raggiunge direttamente.
3. **Uscita verso Internet.** Se c'è, aggiungi la rotta predefinita (la vediamo nella sezione dopo).

🧪 **Esempio svolto: il router A.**

| Rete di destinazione             | Prefisso | Prossimo passo         | Perché                                                             |
| -------------------------------- | -------- | ---------------------- | ------------------------------------------------------------------ |
| 192.168.80.0 (sede A)            | /27      | collegata direttamente | passo 1: interfaccia `.1`                                          |
| 192.168.80.56 (collegamento A-B) | /30      | collegata direttamente | passo 1: interfaccia `.57`                                         |
| 192.168.80.32 (sede B)           | /28      | 192.168.80.58          | passo 2: il vicino è B, che sul collegamento A-B ha `.58`          |
| 192.168.80.48 (sede C)           | /29      | 192.168.80.58          | passo 2: per arrivare a C si passa prima da B, quindi sempre `.58` |
| 192.168.80.60 (collegamento B-C) | /30      | 192.168.80.58          | passo 2: anche questa rete sta dietro B                            |
| 0.0.0.0                          | /0       | 192.168.80.2           | passo 3: il router del provider sta nella LAN di A, all'indirizzo `.2` |



Nota: le tre rotte verso **sede B, sede C e collegamento B–C** hanno lo stesso prossimo passo `.58`, perché quelle reti stanno tutte dalla parte di B. La predefinita ha invece `.2`, il router del provider. In ogni riga il prossimo passo è il router vicino a cui A consegna il pacchetto, non la rete o il PC a cui il pacchetto deve arrivare alla fine.

<u>Per ogni rete lontana, il prossimo passo che scrivi è l'indirizzo del router vicino a cui consegni i pacchetti, quello che il vicino ha sul collegamento che avete in comune.</u>

<details><summary>🃏 <b>Quali sono i tre passi per scrivere la tabella di un router?</b></summary>
1) le reti collegate direttamente; 2) per ogni rete lontana, il vicino da cui passare, preso sul collegamento in comune; 3) la rotta predefinita, se c'è un'uscita verso Internet.
</details>
<details><summary>🃏 <b>Perché tre righe del router A hanno lo stesso prossimo passo .58?</b></summary>
Perché verso la sede B, la sede C e il collegamento B-C il router A ha un solo vicino da cui passare: il router B.
</details>

✏️ **Completa la tabella (4 min).** Questa è la tabella del router B. Le prime tre righe sono già scritte. Completa le ultime due: per ciascuna scrivi il prossimo passo e una frase che spiega perché hai scelto proprio quell'indirizzo.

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
In entrambi i casi il prossimo passo è l'indirizzo dell'altro router sul collegamento in comune, non un indirizzo del router B.
</details>

✏️ **Scrivi la tabella di C (5 min).** Applica i tre passi al router C (senza rotta predefinita). Scrivi tutte le righe: rete di destinazione, prefisso, prossimo passo. Quante righe hanno lo stesso prossimo passo?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Passo 1: <code>192.168.80.48/29</code> (sede C) e <code>192.168.80.60/30</code> (collegamento B-C), entrambe «collegata direttamente».<br>
Passo 2: C ha un solo vicino, il router B, che sul collegamento B-C ha <code>.61</code>. Quindi <code>192.168.80.0/27</code> (sede A), <code>192.168.80.32/28</code> (sede B) e <code>192.168.80.56/30</code> (collegamento A-B) hanno tutte prossimo passo <code>192.168.80.61</code>.<br>
Tre righe hanno lo stesso prossimo passo, perché tutto ciò che sta oltre B passa da B.
</details>

### ✅ Il prossimo passo deve stare su un collegamento diretto

**Nel modello di questa dispensa il prossimo passo (*next hop*) deve essere un indirizzo che il router raggiunge direttamente.** Prima di scriverlo verifica tre cose: l'indirizzo appartiene a un collegamento a cui il tuo router è collegato, è assegnato **all'altro router** (non al tuo router, né a un PC) e quel collegamento è attivo. Controllare solo che l'indirizzo stia nel prefisso giusto non basta, perché potrebbe essere un indirizzo del tuo stesso router.

🧪 **Esempio.** Il router A è collegato direttamente alla sede A (`192.168.80.0/27`) e al collegamento A-B (`192.168.80.56/30`).
- `192.168.80.58` sta nel collegamento A-B **ed è l'indirizzo di B**: A può usarlo come prossimo passo.
- `192.168.80.57` è nella stessa rete, ma appartiene ad A stesso: non è un vicino.
- `192.168.80.62` sta nel collegamento B-C: A non è collegato a quella rete, quindi non può usarlo.

<img src="Allegati/s3-vicino-e-ritorno.svg" width="740" alt="Per andare da A alla sede C il next hop è B, 192.168.80.58: non l'indirizzo di A stesso né quello remoto di C. La risposta deve seguire un percorso di ritorno C-B-A.">

*La destinazione del pacchetto resta sempre il PC remoto, mentre il next hop cambia a ogni router. La risposta è un pacchetto nuovo, con un'altra destinazione, e per viaggiare ha bisogno delle proprie rotte.*

⚠️ Gli apparati reali possono anche usare un next hop che raggiungono passando per un'altra rotta. È un caso più avanzato, che qui non usiamo: la regola dei tre controlli vale per questa dispensa, non è un divieto assoluto del protocollo IP.

<details><summary>🃏 <b>Quando un prossimo passo è valido?</b></summary>
Nel nostro modello, quando è l'indirizzo dell'altro router su un collegamento diretto attivo. <i>Per A è .58, non .57 (sé stesso) né .62 (C remoto).</i>
</details>
<details><summary>🃏 <b>Che cosa succede se il prossimo passo sta in una rete che il router non vede?</b></summary>
Nel modello non è una prima consegna valida: manca un vicino direttamente raggiungibile con quell'indirizzo. <i>Per A, .62 non appartiene al collegamento A–B.</i>
</details>

✏️ **Trova l'errore (3 min).** Sul router A c'è questa riga: rete `192.168.80.48`, prefisso `/29`, prossimo passo `192.168.80.62`. Spiega in una frase quale controllo fallisce e perché, poi scrivi la riga corretta.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Il controllo fallisce perché <code>192.168.80.62</code> appartiene al collegamento B-C (<code>192.168.80.60/30</code>), a cui A non è collegato direttamente. La riga corretta mantiene la destinazione <code>192.168.80.48/29</code> e usa come prossimo passo <code>192.168.80.58</code>, il router B sul collegamento A-B.
</details>

## L'uscita verso Internet

### ✅ Rotta predefinita: gateway del PC e router A

Finora le tabelle conoscono solo le tre sedi. Ma un PC può voler raggiungere `8.8.8.8` (un indirizzo pubblico reale). Se tutte le destinazioni esterne si raggiungono passando dallo stesso router vicino, non conviene scrivere una rotta per ciascuna: basta una sola **rotta predefinita**, scritta `0.0.0.0/0`. Il prefisso `/0` non fissa nessun bit dell'indirizzo, quindi ogni indirizzo IPv4 rientra in quella riga. In IPv6 la rotta predefinita si scrive `::/0`.

Anche il tuo PC ha la sua versione: il **gateway predefinito**, cioè il router a cui consegna tutto ciò che sta fuori dalla propria rete. Puoi vederlo sul tuo dispositivo:
- **Windows:** `ipconfig` nel terminale, voce «Gateway predefinito» (oppure Impostazioni → Rete e Internet → Wi-Fi o Ethernet → Proprietà).
- **Linux:** `ip route`; cerca la riga che inizia con `default via`.
- **macOS:** `route -n get default`; cerca il valore `gateway`.
- **Smartphone:** Impostazioni → Wi-Fi → tocca la rete a cui sei connesso. Cerca «Gateway» o «Router».

Esempio inventato di quello che può comparire su Linux: `default via 192.168.1.1 dev wlan0`. Questa riga significa: «consegna a `192.168.1.1` tutti i pacchetti per cui non hai una riga più specifica». Sul tuo dispositivo l'indirizzo sarà probabilmente diverso.

🧪 **Nelle tre sedi.** Un PC della sede A manda tutto ciò che sta fuori dalla sede al gateway `192.168.80.1` (router A). Il router A cerca nella propria tabella una riga più specifica; se non la trova, applica la propria rotta predefinita e consegna il pacchetto al router del provider, `192.168.80.2`. La tabella completa di A diventa:

| Rete di destinazione | Prefisso | Prossimo passo |
|---|---|---|
| 192.168.80.0 (sede A) | /27 | collegata direttamente |
| 192.168.80.56 (collegamento A-B) | /30 | collegata direttamente |
| 192.168.80.32 (sede B) | /28 | 192.168.80.58 |
| 192.168.80.48 (sede C) | /29 | 192.168.80.58 |
| 192.168.80.60 (collegamento B-C) | /30 | 192.168.80.58 |
| 0.0.0.0 (rotta predefinita) | /0 | 192.168.80.2 |

⚠️ La rotta predefinita **non** è «la rotta per tutto Internet»: è la riga che il router usa solo quando nessun'altra corrisponde. Anche se `0.0.0.0/0` contiene ogni indirizzo, il router confronta tutte le righe che contengono l'indirizzo e sceglie quella con il prefisso più lungo (S2). Poiché `/0` è il prefisso più corto possibile, perde il confronto con qualsiasi altra riga che corrisponde.

<u>Il router applica la rotta predefinita solo se nessuna riga più specifica corrisponde all'indirizzo di destinazione.</u>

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
Per le prime tre destinazioni corrisponde anche la riga <code>/0</code>, ma il router sceglie la riga con il prefisso più lungo; solo per <code>8.8.8.8</code> la riga <code>/0</code> è l'unica che corrisponde, quindi la usa.
</details>

### 🔍 Anche B e C hanno bisogno di un'uscita

Nella tabella di A c'è la rotta predefinita perché il router A è collegato alla stessa rete del provider. I router B e C non lo sono, ma anche i loro PC possono voler raggiungere destinazioni esterne: anche B e C hanno bisogno di una rotta predefinita. Quella di B può avere come prossimo passo il router A, quella di C può avere come prossimo passo il router B.

Attenzione a che cosa risolve: queste rotte indicano ai pacchetti la strada **di andata verso il provider**, ma non bastano a far funzionare tutta la connessione. Servono anche il percorso di ritorno e, poiché i nostri indirizzi sono privati, una traduzione NAT al confine con Internet e filtri adeguati. Qui non configuriamo il NAT.

✏️ **Uscita da B e da C (3 min).** Scrivi la rotta predefinita che serve al router B e quella che serve al router C perché i loro PC escano verso il provider. Per ciascuna scrivi il prossimo passo e perché.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Router B: <code>0.0.0.0/0</code> con prossimo passo <code>192.168.80.57</code>, cioè il router A sul collegamento A-B: il router A è il vicino da cui si arriva al provider.<br>
Router C: <code>0.0.0.0/0</code> con prossimo passo <code>192.168.80.61</code>, cioè il router B sul collegamento B-C: C ha un solo vicino e da B si arriva ad A e poi al provider.<br>
In entrambi i casi il prossimo passo è il vicino verso l'uscita, mai il provider direttamente: B e C non sono collegati alla sua rete.
</details>

## Verificare che funzioni

### ✅ Ping: un messaggio di prova

**Connettività**: la possibilità che due dispositivi si scambino messaggi.

Il **ping** manda un piccolo messaggio di prova a un indirizzo e aspetta la risposta. Se la risposta torna, il messaggio è arrivato a destinazione e la risposta è riuscita a tornare indietro: la strada funziona nei due sensi. Se la risposta non torna, la strada può essere interrotta, ma il ping non dice in quale punto.

🧠 Un ping riuscito dimostra soltanto che quel messaggio e la sua risposta hanno viaggiato bene in quel momento: **non dimostra che un sito o un altro servizio funzioni**. Se il ping fallisce, il traceroute può darti indizi su dove cercare il problema, ma non una diagnosi certa.

⚠️ **Errore comune.** Se il ping non riceve risposta, non è detto che ci sia un guasto. Un **firewall** (un filtro che blocca alcuni messaggi) può bloccare il ping anche quando la rete funziona.

<details><summary>🃏 <b>Che cosa ti dice un ping?</b></summary>
Solo se la risposta torna o no. Non dice in quale punto la strada si interrompe.
</details>

### 🔍 Traceroute: indizi sul percorso

Il **traceroute** raccoglie risposte dai router lungo il percorso. In IPv4 il PC invia messaggi di prova, le **sonde**, ciascuno con un **TTL** (*Time To Live*, «tempo di vita»): un numero che ogni router attraversato riduce di uno. Quando il TTL arriva a zero, il router scarta la sonda e di solito risponde al mittente «tempo scaduto». Il PC prova quindi con TTL 1: la sonda si ferma al primo router, che può rispondere. Poi prova con TTL 2: risponde il secondo router, e così via. Ogni risposta deve **tornare** al PC che ha inviato la sonda.

Il nome del comando dipende dal sistema: Windows usa `tracert`, Linux e macOS usano `traceroute`.

🧪 **Esempio.** Un PC in sede A (`192.168.80.10`) fa traceroute verso un PC in sede C (`192.168.80.50`). Se tutto funziona, la lista è:
1. `192.168.80.1`: router A
2. `192.168.80.58`: router B
3. `192.168.80.62`: router C
4. `192.168.80.50`: il PC in sede C

Questa lista è un esempio semplificato: ogni router risponde con l'indirizzo che sta sul lato da cui è arrivata la sonda, ma un router reale può rispondere con un indirizzo di un'altra sua interfaccia. Un asterisco, o il silenzio dopo la riga 2, significa soltanto «non è arrivata una risposta entro il tempo previsto». Le cause possibili sono tre: la sonda si è fermata, oppure la sonda è arrivata ma la risposta non è tornata, oppure un filtro ha bloccato la risposta. Talvolta compaiono asterischi nel mezzo e poi risposte dai router successivi: in quel caso il percorso non è interrotto in quel punto.

### 🔍 Andata e ritorno: servono due strade

Un messaggio e la sua risposta fanno due viaggi: l'**andata** (da A verso C) e il **ritorno** (da C verso A). Ogni router lungo il percorso deve avere una riga utile per tutti e due i sensi. Per il ping da `192.168.80.10` (sede A) a `192.168.80.50` (sede C):

| Router | Riga per l'andata (verso sede C) | Riga per il ritorno (verso sede A) |
|---|---|---|
| A | `192.168.80.48/29` via `.58` | collegata direttamente |
| B | `192.168.80.48/29` via `.62` | `192.168.80.0/27` via `.57` |
| C | collegata direttamente | `192.168.80.0/27` via `.61` |

Se manca una di queste rotte **e non c'è una rotta alternativa o predefinita adatta**, il ping non riceve risposta, anche se tutte le altre rotte sono giuste. Nel nostro esempio andata e ritorno passano dagli stessi router; in una rete grande possono invece seguire strade diverse.

⚠️ **Errore comune.** Controllare solo la strada di andata e dimenticare il ritorno.

<details><summary>🃏 <b>Perché per un ping servono due strade?</b></summary>
Perché il messaggio va a destinazione e la risposta deve tornare indietro. Ogni router lungo il percorso deve avere una riga per l'andata e una per il ritorno.
</details>

🎮 **Il gestionale non risponde:** la richiesta arriva al server, ma la risposta torna? Segui separatamente andata e ritorno e correggi le righe nelle tabelle; non basta che un indirizzo sembri quello giusto.

<iframe src="Allegati/s3-andata-ritorno.html" title="Diagnosi di una rotta di ritorno mancante fra le tre sedi" width="100%" height="1600" style="border:0;max-width:760px" loading="lazy"></iframe>

🎮 [Apri il gestionale non risponde](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s3-andata-ritorno.html) — osserva prima il guasto, poi prova anche un next hop proprio, remoto o che rimanda indietro.

✏️ **Trova il buco (4 min).** Un PC in sede A fa traceroute verso `192.168.80.50`. Delle risposte «tempo scaduto» vede solo `192.168.80.1` e `192.168.80.58`; dalle tappe successive non riceve risposte utili. Nel modello manca una sola rotta e non ci sono alternative: considera un problema di andata e uno di ritorno compatibili con questa traccia incompleta. Scrivi router, rete, prefisso e prossimo passo delle due rotte da controllare. Non assumere che ogni apparato produca gli stessi messaggi d'errore.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Andata: sul router B manca <code>192.168.80.48/29</code> con prossimo passo <code>192.168.80.62</code>. Il messaggio arriva a B ma non può proseguire verso C.<br>
Ritorno: sul router C manca <code>192.168.80.0/27</code> con prossimo passo <code>192.168.80.61</code>. Il messaggio arriva a C, ma la risposta non sa tornare, quindi la lista si ferma.<br>
Il sintomo non distingue le due ipotesi: si controllano le tabelle di B e di C. Una prova nel verso opposto può aggiungere indizi, ma non sostituisce il controllo: anche le sue risposte richiedono rotte di ritorno.<br>
In una rete reale anche i firewall possono bloccare le risposte: il traceroute indica dove cercare, non prova da solo quale riga manchi.
</details>

🔧 **In laboratorio:** ping e traceroute si provano in Packet Tracer, sulla stessa topologia. Qui li leggiamo su carta, senza comandi.

## Statico o dinamico

### ✅ Il confronto: chi scrive, chi si adatta

Il **routing dinamico** è l'alternativa allo statico: i router si scambiano da soli le informazioni sulle strade, usando i **protocolli di routing**, cioè insiemi di regole per scambiarsi queste informazioni. Lo vedremo nella S4; qui serve il confronto.

| Caratteristica | Routing statico | Routing dinamico |
|---|---|---|
| Chi scrive la tabella | una persona, riga per riga | il router, con le informazioni dei vicini |
| Aggiungere una sede | una persona aggiorna le rotte necessarie, a meno che siano già coperte da una rotta riassuntiva o predefinita | il protocollo può diffondere ai router le informazioni sulla nuova sede |
| Se un collegamento cade | il router può accorgersi del guasto sul proprio collegamento, ma senza una rotta di riserva scritta in anticipo non trova una nuova strada | i router si accorgono del guasto, si scambiano informazioni e, se esiste una strada alternativa, la scelgono |
| Traffico sulla rete | nessun messaggio in più | messaggi di aggiornamento fra router |
| Dove conviene | reti piccole e stabili | reti grandi o che cambiano spesso |

🧠 Il routing statico non è «sbagliato»: la nostra soluzione usa 8 rotte specifiche, più le eventuali rotte predefinite, e funziona bene. Quando però la rete cresce o cambia spesso, aggiornare le righe a mano diventa faticoso e si sbaglia facilmente: è uno dei motivi per cui esiste il routing dinamico. Esistono anche configurazioni statiche con rotte di riserva e controlli, che qui non trattiamo.

<u>Nel routing statico una persona scrive le rotte a mano, e conviene quando la rete è piccola e cambia poco. Nel routing dinamico sono i router ad aggiornare le tabelle, e conviene quando la rete è grande o cambia spesso.</u>

<details><summary>🃏 <b>Chi scrive la tabella nel routing statico? E nel dinamico?</b></summary>
Nello statico una persona, riga per riga. Nel dinamico il router stesso, con le informazioni che riceve dai vicini.
</details>
<details><summary>🃏 <b>Quando conviene il routing statico?</b></summary>
In reti piccole e stabili: poche rotte, pochi cambiamenti, nessun traffico in più. *Esempio: le tre sedi di questa dispensa.*
</details>
<details><summary>🃏 <b>Che cos'è un protocollo di routing?</b></summary>
Un insieme di regole con cui i router si scambiano informazioni sulle strade, per costruire da soli le tabelle.
</details>

## 🎮 Mettiti alla prova

[**Operazione Next Hop**](./Operazione%20Next%20Hop.html) · [Apri su GitHub Pages](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Operazione%20Next%20Hop.html)

Per consolidare la lezione bastano i primi tre scenari: una risposta che non torna, tre router da collegare e rotte da correggere. I livelli successivi sono facoltativi.

## 📚 Fonti e risorse

- **RFC** (*Request for Comments*): documenti tecnici che descrivono protocolli e standard di Internet.
- **CIDR** (*Classless Inter-Domain Routing*): notazione che indica il prefisso di una rete, come `/24`.
- RFC 4632, notazione dei prefissi CIDR: <https://www.rfc-editor.org/rfc/rfc4632>
- RFC 1812, requisiti per i router IPv4: <https://www.rfc-editor.org/rfc/rfc1812>
- RFC 791, protocollo IP (il campo TTL): <https://www.rfc-editor.org/rfc/rfc791>
- RFC 4291, indirizzamento IPv6: <https://www.rfc-editor.org/rfc/rfc4291>
- Libro di testo: Baldino, Rondano, Spano, Iacobelli, *Internetworking Sistemi e Reti*, Juvenilia Scuola, Unità 5, lezione 1.
- Schema 1 (topologia e tabelle): opera propria, in SVG, con valori inventati.
- Schema del vicino e del ritorno e simulazione del gestionale: originali per questa dispensa; il guasto simulato riguarda le rotte, non un server reale.
- Foto [Cisco 2503 con coperchio rimosso](https://commons.wikimedia.org/wiki/File:Cisco-2503-router-hdr-0a.jpg), **Adamantios**, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), ridimensionata.

⬅️ [S2](./%28STU%29%204DI%20nov-dic%20S2%20-%20Router%20e%20tabelle%20di%20routing.md) · 🏠 [Indice](../README.md) · [S4](./%28STU%29%204DI%20nov-dic%20S4%20-%20Introduzione%20al%20routing%20dinamico.md) ➡️

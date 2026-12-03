⬅️ [S1](./%28STU%29%204DI%20nov-dic%20S1%20-%20IPv6.md) · 🏠 [Indice](../README.md) · [S3](./%28STU%29%204DI%20nov-dic%20S3%20-%20Routing%20statico.md) ➡️

**Libro: Unità 5 circa**
# 🧭 Router e tabelle di routing

**4DI · Novembre-Dicembre · S2 · Teoria**

⏱️ **Tempo di studio: circa 35 minuti.** ✅ essenziale: 25 min. 🔍 e 🤓 facoltativi: 10 min. Nessun compito obbligatorio a casa.

> **Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo · 📜 storia · 🧪 esempio · ⚠️ errore comune · 🧠 da ricordare · ✏️ da fare · 🎮 interazione · 🃏 flashcard · 🔧 In laboratorio

*Valori inventati per l'esercizio, salvo quelli dichiarati reali: `0.0.0.0/0` (rotta predefinita), `8.8.8.8` (indirizzo pubblico reale), `203.0.113.0/24` (blocco riservato alla documentazione).*

## 🗺️ Mappa

<img src="Allegati/4di-nov-dic-s2-router-e-tabelle-di-routing-mappa-1.svg" alt="Mappa mentale: Router e tabelle di routing" width="100%">

Se il telefono è collegato al Wi-Fi ma un sito non si apre, una possibile causa è la strada d'uscita dalla rete. Per raggiungere un server su un'altra rete, il PC consegna la richiesta al **router**, che consulta la propria tabella per scegliere la direzione. Questa dispensa spiega che cos'è un router, come si legge la tabella e come si sceglie una riga.

## Router, switch e gateway

### ✅ Router: collega reti diverse

**Rete locale** (LAN): dispositivi che si parlano direttamente, come i PC di un'aula o di una casa.

**Router** (instradatore): apparecchio che collega due o più reti e decide, per ogni pacchetto, in quale direzione mandarlo. Esempio: il router di casa tua, quello con la lucina del Wi-Fi, collega la **rete di casa** (PC, telefono, TV) alla rete del **provider**, cioè la rete di chi ti dà Internet.

Nel modello della lezione, il router ha un'interfaccia per ciascuna rete collegata e un indirizzo in quella rete. Negli apparati reali esistono anche interfacce logiche e più indirizzi sulla stessa interfaccia: una presa fisica non equivale sempre a una sola rete.

🧠 **Dove agisce:** inoltra i pacchetti da una rete a un'altra. Dire che sta «sul confine» significa che collega reti diverse: le sue interfacce appartengono alle reti collegate.

<img src="Allegati/rete-casa-router-cc0.png" width="560" alt="Schema di una rete domestica: il router collega la LAN di casa a Internet">

*Una rete di casa: il router è il punto in cui la LAN incontra Internet.* Fonte e licenza in fondo.

<img src="Allegati/router-cisco-1900.jpg" width="560" alt="Un router Cisco 1900 Series, l'apparato largo in basso, montato in un armadio di rete.">

*Un router aziendale reale. Quello domestico riunisce spesso nello stesso contenitore router, switch e punto di accesso Wi-Fi: sono funzioni diverse, anche se vedi una sola scatola.*

<details>
<summary>🃏 <b>Che cos'è un router?</b></summary>
Un apparecchio che collega due o più reti diverse e decide dove mandare ogni pacchetto.
</details>
<details>
<summary>🃏 <b>Tra quali reti sta il router di casa?</b></summary>
Fra la LAN di casa e la rete del provider.
</details>

✏️ **Disegna i confini (2 min).** Disegna quattro cerchi: aula, server, segreteria, Internet. Metti un quadratino dove sta il router e scrivi su ogni tratto quale rete collega. Quanti tratti hai disegnato?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Un possibile disegno mette R al centro e quattro tratti verso aula, server, segreteria e Internet. Etichetta i tratti «rete aula», «rete server», «rete segreteria» e «collegamento verso il provider». Controlla che ciascuna delle tre reti locali sia collegata a R, non direttamente alle altre. Il cerchio Internet è una semplificazione: R è collegato alla rete del provider, non direttamente a ogni rete di Internet.
</details>

### ✅ Switch e router: chi lavora dove

Lo **switch Ethernet di livello 2** collega i dispositivi dentro la stessa rete locale: consegna i **frame**, le unità di trasmissione Ethernet, usando gli indirizzi delle schede di rete (già visti a settembre-ottobre). Qui consideriamo switch di questo tipo, non apparati che svolgono anche funzioni di routing.

Il **PC** decide se la destinazione è locale confrontandola con il proprio prefisso. Se è esterna, consegna il pacchetto al gateway; lo switch trasporta il frame fino al router, ma non sceglie una rotta fra reti diverse.

| Apparato | Dove agisce | Collega |
|---|---|---|
| Switch | dentro una rete locale | PC, stampanti e server della stessa rete |
| Router | fra reti diverse | la rete di casa e quella del provider |

<u>Lo switch collega dispositivi nella stessa rete; il router collega reti diverse.</u>

⚠️ Non confondere: uno switch che «manda in rete» un pacchetto non sa quale strada prenderà. Lo decide il router.

<details>
<summary>🃏 <b>Che cosa non fa uno switch?</b></summary>
Uno switch di livello 2 non sceglie rotte IP fra reti diverse: trasporta i frame nel collegamento locale.
</details>
<details>
<summary>🃏 <b>Dove sta un router rispetto a una rete?</b></summary>
Ha un'interfaccia in ogni rete collegata; inoltra i pacchetti fra queste reti.
</details>

### ✅ Gateway: la porta verso l'altra rete

**Gateway** (gateway predefinito, porta di uscita): l'indirizzo del router sulla rete in cui si trova un PC. Il PC dice: «tutto ciò che non è nella mia rete, mandalo a lui».

🧪 **Esempio (valori inventati).** Un PC in aula ha indirizzo **`172.20.1.23/24`**, quindi appartiene a `172.20.1.0/24`. Il gateway è `172.20.1.1`: l'indirizzo di R nella stessa rete.

| Il PC vuole raggiungere | Confronto con il proprio `/24` | Prima consegna |
|---|---|---|
| `172.20.1.80` | Stessi primi 24 bit: destinazione locale | Direttamente al dispositivo, attraverso lo switch |
| `172.20.2.9` | Prefisso diverso: destinazione remota | Al gateway `172.20.1.1`, attraverso lo switch |

Il pacchetto per `172.20.2.9` **mantiene quella destinazione IP** durante l'inoltro fra le reti interne del caso. Il gateway non la sostituisce con il proprio indirizzo: è il primo destinatario della consegna locale. Il NAT è un'operazione distinta.

🧪 **Verifica sul tuo PC.** Cerca il gateway predefinito: è l'indirizzo del router sulla tua rete.
- **Windows:** apri *Impostazioni → Rete e Internet* oppure esegui `ipconfig` e cerca «Gateway predefinito».
- **Linux:** esegui `ip route`; la riga che inizia con `default via` mostra il gateway.
- **macOS:** esegui `route -n get default`; il valore accanto a `gateway` è il gateway predefinito.

<u>Il gateway è il router visto dal PC: la porta per uscire.</u>

⚠️ Il gateway non è la destinazione. È solo la prima tappa verso l'esterno.

<details>
<summary>🃏 <b>Che cos'è il gateway di un PC?</b></summary>
L'indirizzo del router sulla rete del PC: la porta per uscire verso le altre reti.
</details>
<details>
<summary>🃏 <b>Per il PC <code>172.20.1.23/24</code>, il gateway <code>172.20.1.1</code> è sulla stessa rete?</b></summary>
Sì: il gateway <code>172.20.1.1</code> sta nella rete <code>172.20.1.0/24</code> dell'aula.
</details>

### 🔍 Interfacce: un router, più indirizzi

**Interfaccia**: il punto di collegamento, fisico o logico, di un apparato a una rete. Nel nostro esempio ogni rete ha un'interfaccia distinta di R, con un indirizzo **dentro quella rete**.

Il **prefisso** (il numero dopo la barra, come `/24`) dice quanti bit iniziali identificano la rete. Richiamo di S5 sett-ott: `/24` significa 256 indirizzi.

🧪 **La scuola (valori inventati).** Un router R con quattro interfacce:

| Rete                           | Prefisso         | Indirizzo di R su quella rete | Chi ci sta                                     |
| ------------------------------ | ---------------- | ----------------------------- | ---------------------------------------------- |
| Aula                           | `172.20.1.0/24`  | `172.20.1.1`                  | PC dell'aula                                   |
| Server                         | `172.20.2.0/24`  | `172.20.2.1`                  | il server della scuola                         |
| Segreteria                     | `172.20.3.0/24`  | `172.20.3.1`                  | PC della segreteria                            |
| Collegamento verso il provider | `203.0.113.0/30` | `203.0.113.2`                 | il router P del provider, che ha `203.0.113.1` |

*Il collegamento verso il provider è un `/30`: quattro indirizzi, due utili. Bastano per collegare due apparati.*

🧠 **Richiamo di S3 sett-ott:** un indirizzo IPv4 ha 32 bit, cioè quattro numeri da 0 a 255. Il prefisso separa la parte che identifica la rete da quella dell'apparecchio. Ogni riga della tabella di R usa questa stessa separazione.

Ogni riga descrive una rete a cui R è collegato. R è il vigile di quattro strade.

<img src="Allegati/s2-router-quattro-reti.svg" width="740" alt="R collega aula 172.20.1.0/24, server 172.20.2.0/24, segreteria 172.20.3.0/24 e il collegamento al provider 203.0.113.0/30. Su ciascuna rete ha un indirizzo diverso.">

*Stesso router, quattro indirizzi: il PC usa quello della propria LAN come gateway. Il router P del provider è un vicino di R, non la destinazione finale.*

<details>
<summary>🃏 <b>Quante interfacce ha R nell'esempio?</b></summary>
Quattro: una per rete (tre LAN e il collegamento verso il provider).
</details>
<details>
<summary>🃏 <b>Un'interfaccia ha un indirizzo di quale rete?</b></summary>
Della rete a cui è collegata: il suo indirizzo sta dentro quel prefisso.
</details>

✏️ **Prevedi un indirizzo (2 min).** Un PC nuovo entra nella rete della segreteria. Scrivi un indirizzo plausibile per lui, poi controlla la tabella: il suo indirizzo deve stare in `172.20.3.0/24`.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Un esempio è <code>172.20.3.10/24</code>, purché non sia già assegnato. Sono utilizzabili gli indirizzi da <code>172.20.3.1</code> a <code>172.20.3.254</code>, ma <code>172.20.3.1</code> è già del router. Escludi <code>172.20.3.0</code> (rete) e <code>172.20.3.255</code> (broadcast).
</details>

### 🤓 Gli IMP della rete ARPANET

📜 **ARPANET** è una delle prime reti di computer, avviata nel 1969. I suoi nodi usavano apparecchi chiamati **IMP** (*Interface Message Processor*): ricevevano i messaggi e li inoltravano verso altri nodi, come fanno oggi i router.

<img src="Allegati/imp-arpanet-schema.svg" width="640" alt="Schema semplificato: i computer dei quattro nodi ARPANET si collegano ciascuno a un IMP, che inoltra i messaggi verso gli altri nodi">

*Schema semplificato: ogni computer raggiungeva la rete attraverso il proprio IMP, che inoltrava i messaggi verso un altro nodo.*
## Tabella di instradamento

### ✅ Il modello: confine → direzione

**Tabella di instradamento** (*routing table*): elenco di righe. Ogni riga indica una rete di destinazione e la direzione da seguire per raggiungerla.

**Rotta** (*route*): una riga della tabella.

Il modello più semplice ha due colonne:

| Confine (prefisso) | Direzione |
|---|---|
| `172.20.1.0/24` (aula) | direttamente sulla rete dell'aula |
| `172.20.2.0/24` (server) | direttamente sulla rete del server |
| `172.20.3.0/24` (segreteria) | direttamente sulla rete della segreteria |
| `203.0.113.0/30` (collegamento provider) | direttamente sulla rete del provider |
| `0.0.0.0/0` (tutto il resto) | verso `203.0.113.1` (provider) |

⚠️ **Questo è un modello, non il funzionamento esatto di un apparato.** Nella pratica le righe hanno più colonne, come nella tabella che segue.

<u>Una riga = un confine + una direzione.</u>

<details>
<summary>🃏 <b>Che cosa collega ogni riga della tabella?</b></summary>
Un confine di rete (un prefisso) a una direzione da prendere.
</details>
<details>
<summary>🃏 <b>Che cosa significa il /24 in <code>172.20.1.0/24</code>?</b></summary>
I primi 24 bit identificano la rete: sono 256 indirizzi. <i>Esempio: 172.20.1.0 fino a 172.20.1.255.</i>
</details>

### ✅ La tabella in pratica

Il **prossimo passo** (*next hop*) è il router vicino a cui consegnare il pacchetto perché continui il viaggio. Nella colonna «Prossimo passo» il trattino vuol dire: la destinazione è direttamente su una rete collegata, non serve un vicino.

| Rete di destinazione | Prefisso | Prossimo passo | Interfaccia d'uscita          |
| -------------------- | -------- | -------------- | ----------------------------- |
| `172.20.1.0`         | `/24`    | — (collegata)  | aula, `172.20.1.1`            |
| `172.20.2.0`         | `/24`    | — (collegata)  | server, `172.20.2.1`          |
| `172.20.3.0`         | `/24`    | — (collegata)  | segreteria, `172.20.3.1`      |
| `203.0.113.0`        | `/30`    | — (collegata)  | verso provider, `203.0.113.2` |
| `0.0.0.0`            | `/0`     | `203.0.113.1`  | verso provider, `203.0.113.2` |

🧠 La tabella semplificata contiene **cinque righe: quattro reti collegate e una rotta predefinita**. Le rotte collegate derivano dalle interfacce configurate e attive: non vanno confuse con percorsi remoti da scrivere a mano. Omettiamo le ulteriori righe locali che un sistema reale può mostrare.

🔧 **In laboratorio:** sugli apparati reali la tabella si legge con un comando. Qui la leggiamo solo su carta.

<details>
<summary>🃏 <b>Che cos'è il prossimo passo?</b></summary>
Il router vicino a cui consegnare il pacchetto, non la destinazione finale.
</details>

✏️ **Disegna il percorso (4 min).** Su uno schema con tre reti (aula, server, segreteria) e il provider, traccia il percorso di un pacchetto dal PC dell'aula a un PC della segreteria. Scrivi accanto a ogni passo la riga della tabella che lo decide.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Un esempio è <code>PC aula 172.20.1.23 → R → PC segreteria 172.20.3.200</code>. Il PC dell'aula usa il gateway <code>172.20.1.1</code> perché la destinazione è fuori dalla sua rete <code>172.20.1.0/24</code>. R sceglie la riga <code>172.20.3.0/24</code> e consegna dalla propria interfaccia <code>172.20.3.1</code> direttamente sulla rete segreteria: non serve un altro router. Controlla che il percorso non passi né dalla rete server né dal provider.
</details>

### 🔍 Il prossimo passo: il vicino, non la destinazione

🧪 **Un pacchetto verso `8.8.8.8` (indirizzo pubblico reale).** Parte dal PC dell'aula, `172.20.1.23`:

```text
PC aula 172.20.1.23 → R (172.20.1.1) → P (203.0.113.1) → … → 8.8.8.8
```

R non conosce l'intero itinerario fino a `8.8.8.8`: la sua rotta predefinita indica P come prossimo passo. Da P in poi decide P, con la sua tabella. Una riga di uscita **non garantisce** che tutti i router successivi sappiano proseguire o che la risposta possa tornare.

<details>
<summary>🃏 <b>Il prossimo passo è sempre la destinazione finale?</b></summary>
No: è il vicino a cui il router consegna il pacchetto per il tratto successivo.
</details>
<details>
<summary>🃏 <b>Chi decide la tappa successiva dopo P?</b></summary>
Il router P, con la sua tabella.
</details>

### 🤓 Le tabelle delle reti grandi

Un router domestico conosce poche reti e di solito usa una rotta predefinita per raggiungere il provider. I router degli operatori, invece, gestiscono molte destinazioni: la tabella contiene solo le rotte utili a quel router, non una mappa dettagliata di ogni dispositivo di Internet.

## 🎯 Scegliere la riga giusta

### ✅ Trovare la riga: tre passi

Per un indirizzo di destinazione, il router segue tre passi. Usa le stesse etichette in ogni esercizio:

1. **trova il prefisso**: quali righe contengono l'indirizzo? (i bit del prefisso coincidono)
2. **scegli la riga**: se ce n'è una, è quella; se ce ne sono più, vince la più stretta (vedi 🔍);
3. **controlla la direzione**: se la destinazione è su una rete collegata direttamente, il router la raggiunge dalla sua interfaccia; altrimenti consegna il pacchetto al prossimo passo, che deve essere un router vicino raggiungibile da una delle sue reti.

Se **nessuna** riga corrisponde e non c'è una rotta predefinita, il router non inventa un percorso: scarta il pacchetto. Nel nostro modello confrontiamo solo il prefisso delle rotte già utilizzabili, senza casi a parità di prefisso.

🧪 **Tre pacchetti (valori inventati) sulla tabella di R:**

| Destinazione | Righe che la contengono | Riga scelta | Direzione |
|---|---|---|---|
| `172.20.2.9` | `172.20.2.0/24`, `0.0.0.0/0` | `172.20.2.0/24` | direttamente sulla rete server |
| `172.20.3.200` | `172.20.3.0/24`, `0.0.0.0/0` | `172.20.3.0/24` | direttamente sulla rete segreteria |
| `203.0.113.1` | `203.0.113.0/30`, `0.0.0.0/0` | `203.0.113.0/30` | direttamente al vicino P |
| `8.8.8.8` | `0.0.0.0/0` | `0.0.0.0/0` | verso `203.0.113.1` |

<u>Il prefisso decide quali bit devono coincidere: nella riga, i primi bit dell'indirizzo sono quelli della rete.</u>

<details>
<summary>🃏 <b>Che cosa devono avere in comune un indirizzo e un prefisso per stare nella stessa riga?</b></summary>
I primi bit, quelli indicati dal prefisso, devono coincidere con la rete.
</details>

✏️ **Prevedi prima (3 min).** Per `172.20.1.200` e per `172.20.4.10` scrivi quale riga sceglie R, prima di rileggere la tabella. Quale delle due finisce sulla rotta predefinita, e perché?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Per <code>172.20.1.200</code> vince <code>172.20.1.0/24</code>: R consegna direttamente sulla rete aula. Per <code>172.20.4.10</code> vince <code>0.0.0.0/0</code>, con prossimo passo <code>203.0.113.1</code>: nessuna delle tre righe <code>/24</code> contiene quell'indirizzo.
</details>

### ✅ Rotta predefinita: la riga di ultima istanza

**Rotta predefinita** (*default route*): la riga `0.0.0.0/0`. Il prefisso `/0` non richiede nessun bit uguale: contiene ogni indirizzo IPv4. Il router la usa quando nessuna riga più stretta corrisponde.

🧠 Analogia: se non conosci la strada giusta, prendi la strada d'uscita. Non ti porta direttamente a destinazione: ti porta al router successivo.

⚠️ La rotta predefinita non è «tutto Internet». È il prossimo passo per ciò che la tabella non sa. Se il vicino non sa nulla, il pacchetto si ferma lì.

<details>
<summary>🃏 <b>Che cos'è la rotta predefinita?</b></summary>
La riga <code>0.0.0.0/0</code>, usata quando nessun'altra riga corrisponde.
</details>
<details>
<summary>🃏 <b>Quanti bit devono coincidere con un prefisso <code>/0</code>?</b></summary>
Nessuno: per questo ogni indirizzo rientra nella riga <code>0.0.0.0/0</code>.
</details>

✏️ **Trova la riga mancante (3 min).** Q ha le rotte collegate `172.20.1.0/24`, `172.20.2.0/24` e `203.0.113.0/30`, ma nessuna rotta predefinita. La sua interfaccia verso il provider è `203.0.113.2/30`; P ha `203.0.113.1`. Un pacchetto per `8.8.8.8` non trova riga. Scrivi la rotta da aggiungere.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Rete <code>0.0.0.0</code>, prefisso <code>/0</code>, prossimo passo <code>203.0.113.1</code>. Il vicino è raggiungibile sulla rete collegata <code>203.0.113.0/30</code>. La nuova riga permette la prima consegna verso l'esterno; non crea da sola né il collegamento né tutte le rotte successive.
</details>

### 🔍 Due righe corrispondono: vince la più stretta

Quando più righe contengono lo stesso indirizzo, il router sceglie quella con il **prefisso più lungo** (la più stretta). È la regola della *corrispondenza sul prefisso più lungo*: si legge come «vince la riga più specifica».

🧪 **Riga ipotetica (inventata), non nella tabella di R:** `172.20.0.0/16`, cioè tutta la scuola. Per `172.20.2.9` corrispondono tre righe:

| Riga | Numero di indirizzi | Vince? |
|---|---|---|
| `0.0.0.0/0` | 2^32 = 4 294 967 296 | no, è la più larga |
| `172.20.0.0/16` | 2^16 = 65 536 | no, è più larga di `/24` |
| `172.20.2.0/24` | 2^8 = 256 | **sì**, è la più stretta |

<u>Più il prefisso è lungo, più la riga è stretta e vince.</u>

⚠️ Il numero di indirizzi cresce al diminuire del prefisso: `/24` ne ha 256, `/16` ne ha 65 536.

**Non è una ricerca dall'alto verso il basso.** Anche se sposti la rotta predefinita in cima alla tabella, una `/24` corrispondente resta preferita. Prima si cercano le righe che contengono la destinazione, poi si confrontano le lunghezze dei loro prefissi.

<details>
<summary>🃏 <b>Se due righe contengono l'indirizzo, quale vince?</b></summary>
Quella con il prefisso più lungo, cioè la più stretta.
</details>
<details>
<summary>🃏 <b>Quanti indirizzi ha un prefisso <code>/24</code>?</b></summary>
256, perché restano 8 bit liberi (2^8).
</details>

🎮 **Il centralino dei pacchetti:** inserisci una destinazione e avanza fra confronto, scelta e consegna. Aggiungi o togli la rotta di riepilogo `/16`, oppure togli la predefinita: la destinazione non cambia, ma possono cambiare le informazioni disponibili a R.

<iframe src="Allegati/s2-scelta-rotta.html" title="Scelta della rotta: prefissi corrispondenti, riga più specifica e prossimo passo" width="100%" height="1350" style="border:0;max-width:760px" loading="lazy"></iframe>

🎮 [Apri il centralino dei pacchetti](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s2-scelta-rotta.html) — confronta `172.20.2.9`, `172.20.4.10`, `203.0.113.1` e `8.8.8.8`.

## Tre idee da ricordare

### ✅ Tre fraintendimenti da correggere

| Idea sbagliata                        | Idea giusta                                                |
| ------------------------------------- | ---------------------------------------------------------- |
| Il router conosce tutta la rete       | conosce solo le righe della sua tabella                    |
| Il prossimo passo è il sito finale    | è il vicino a cui consegnare il pacchetto                  |
| La rotta predefinita è tutto Internet | è la riga di ultima istanza, per ciò che la tabella non sa |

✏️ **Spiega in una frase (2 min).** Perché il router R dell'esempio non deve sapere dove sta `8.8.8.8`? Scrivila come se la spiegassi a un compagno.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Una possibile frase: «R non deve conoscere tutto il percorso fino a <code>8.8.8.8</code>: gli basta consegnare il pacchetto al provider <code>203.0.113.1</code>, indicato dalla rotta predefinita, e il router successivo deciderà come proseguire». Controlla che la frase distingua il prossimo passo dalla destinazione finale.
</details>

<details>
<summary>🃏 <b>Il router conosce tutta la rete?</b></summary>
No: conosce solo le righe della sua tabella.
</details>
<details>
<summary>🃏 <b>La rotta predefinita porta a tutto Internet?</b></summary>
No: è la riga usata per ciò che non ha altra riga; il resto lo decidono i router successivi.
</details>

## 📚 Fonti e risorse

- **Schema originale** degli IMP di ARPANET, realizzato per questa dispensa.
- **Foto del router Cisco 1900 Series:** Maraguache, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), ridimensionata; [pagina del file su Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Router_Cisco_1900_series.jpg).
- Lo schema delle quattro reti e il centralino interattivo sono originali per questa dispensa. Il centralino mostra una decisione locale, non una connessione completa a Internet.
- **Immagine** «Home LAN local area network example diagram» (schema di rete domestica con router): autore Own work (utente di Wikimedia Commons), licenza **CC0 1.0** (pubblico dominio), <https://commons.wikimedia.org/wiki/File:Home_LAN_local_area_network_example_diagram.png>.
- **RFC** (*Request for Comments*): documenti tecnici che descrivono protocolli e standard di Internet. Sono pubblicati dall'**IETF** (*Internet Engineering Task Force*), il gruppo che sviluppa questi standard.
- **RFC 791**, *Internet Protocol* (IPv4): <https://www.rfc-editor.org/rfc/rfc791>.
- **RFC 1812**, *Requirements for IP Version 4 Routers*: <https://www.rfc-editor.org/rfc/rfc1812>. È il documento che descrive che cosa deve fare un router IPv4: leggilo solo se ti incuriosisce.
- **RFC 5737**, indirizzi riservati alla documentazione (`203.0.113.0/24`): <https://www.rfc-editor.org/rfc/rfc5737>.
- **Storia degli IMP**: voce *Interface Message Processor* su Wikipedia: <https://en.wikipedia.org/wiki/Interface_Message_Processor>.
- **Libro di testo**: Baldino, Rondano, Spano, Iacobelli, *Internetworking Sistemi e Reti*, Juvenilia Scuola (capitolo sul routing).

---

⬅️ [S1](./%28STU%29%204DI%20nov-dic%20S1%20-%20IPv6.md) · 🏠 [Indice](../README.md) · [S3](./%28STU%29%204DI%20nov-dic%20S3%20-%20Routing%20statico.md) ➡️

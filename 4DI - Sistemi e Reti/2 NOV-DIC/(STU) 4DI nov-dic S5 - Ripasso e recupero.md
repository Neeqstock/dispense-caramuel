⬅️ [S4](./%28STU%29%204DI%20nov-dic%20S4%20-%20Introduzione%20al%20routing%20dinamico.md) · 🏠 [Indice](../README.md)

# 🧠 Ripasso e recupero

**4DI · Novembre-Dicembre · S5 · Teoria**

⏱️ **Tempo di studio: circa 50 minuti**, in tre sessioni brevi. ✅ essenziale: 30 min. 🔍 per il voto alto: 20 min. 🤓 si può saltare. Nessun argomento nuovo, nessun compito obbligatorio a casa. I valori degli esercizi sono inventati per l'esercizio, salvo dove è dichiarato reale.

> **Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo · 📜 storia · ⚙️ tecnica · 🧪 esempio · 🧠 da ricordare · ✏️ da fare · ⚠️ errore comune · 🔁 ripasso · 🩹 recupero · 🔧 in laboratorio · 🃏 flashcard (rispondi a voce, poi apri)

## 🗺️ Mappa del bimestre

<img src="Allegati/4di-nov-dic-s5-ripasso-e-recupero-mappa-html-1.svg" alt="Mappa mentale: 🧠 Ripasso e recupero" width="100%">

## 📜 Il pacchetto e il confine

📜 Il 29 ottobre 1969 due computer dell'ARPANET, uno all'UCLA e uno allo SRI in California, provano a scambiarsi la parola «LOGIN». Arrivano solo le prime due lettere, «LO», poi il sistema va in crash. Era il primo collegamento fra due computer di una rete a pacchetti, e le regole per instradare i dati sulle reti erano ancora tutte da inventare.

Quarant'anni dopo, il 3 febbraio 2011, la IANA (l'ente che distribuisce i blocchi di indirizzi IP) assegna gli ultimi grandi blocchi liberi di IPv4. Il 6 giugno 2012 il *World IPv6 Launch* accende in modo permanente il nuovo spazio di indirizzi a 128 bit. Eppure un principio non è cambiato: <u>nessun pacchetto conosce il percorso completo fino alla destinazione. A ogni router, la tabella di quel router indica soltanto il prossimo passo.</u>

**A che cosa ti serve mettere insieme questi quattro pezzi?** I quattro pezzi sono: gli indirizzi IPv6, la tabella di routing, le rotte statiche e il routing dinamico. Oggi qualsiasi rete reale, dal tuo telefono in 5G a un'azienda con più sedi, li usa tutti insieme: indirizzi IPv6 per identificare i dispositivi, tabelle di routing per decidere la strada, rotte statiche verso il provider o la VPN, routing dinamico per continuare a funzionare quando un collegamento si guasta. Questo ripasso ti allena a leggere una rete come fa un tecnico. Devi capire *chi* manda il pacchetto, *quale riga* della tabella decide la strada e *perché* il pacchetto arriva oppure si ferma.

## 🌐 IPv6: lo spazio nuovo

### ✅ 128 bit, compressione e tre tipi

Con 32 bit IPv4 offre circa 4,3 miliardi di indirizzi ($2^{32}$). IPv6 usa **128 bit** ($2^{128}$, circa $3{,}4 \times 10^{38}$ indirizzi). Un indirizzo IPv6 si scrive in **otto gruppi** da 16 bit ciascuno, in esadecimale, separati da due punti.

🧪 **Esempio:** l'indirizzo `2001:0db8:0000:0000:0000:0000:0000:0001` si può scrivere in forma compressa come `2001:db8::1`. Il prefisso `2001:db8::/32` è un blocco riservato agli esempi e alla documentazione (RFC 3849): non viene assegnato a reti vere.

⚙️ **Per comprimere un indirizzo si fanno due passaggi:**
1. In ogni gruppo togli gli zeri iniziali (`0db8` diventa `db8`, `0000` diventa `0`).
2. Sostituisci con `::` una sequenza di gruppi che valgono tutti zero. <u>Puoi usare il simbolo `::` una volta sola in un indirizzo</u>: con due `::` non si capirebbe quanti gruppi di zeri sostituisce ciascuno, e l'indirizzo sarebbe ambiguo.

Guardando le prime cifre, riconosci subito tre tipi di indirizzo:
- **Globale unicast** (`2000::/3`, cioè inizia per `2` o `3`): è un indirizzo pubblico, unico al mondo, raggiungibile su Internet.
- **Link-local** (`fe80::/10`): vale solo sul collegamento locale (il cavo o il Wi-Fi a cui sei collegato). Il router non lo inoltra su altre reti.
- **Multicast** (`ff00::/8`): è un indirizzo che raggiunge un gruppo di dispositivi. Per esempio `ff02::1` raggiunge tutti i dispositivi del collegamento locale. In IPv6 il multicast prende il posto del broadcast di IPv4.

⚠️ Errore comune: pensare che con IPv6 il prefisso non serva più. Il prefisso serve ancora, perché indica quali bit identificano la rete e quali identificano l'interfaccia.

### 🔍 Il /64 delle reti locali

Nelle reti locali si usa di solito il prefisso **`/64`**: i primi 64 bit (i primi quattro gruppi) identificano la rete, gli ultimi 64 bit identificano l'interfaccia. Con 64 bit per le interfacce una rete `/64` ha $2^{64}$ indirizzi disponibili. ⚠️ `/64` indica 64 bit di rete, non «64 host».

### 🤓 Perché IPv4 e IPv6 convivono

Il NAT (visto in sett-ott) ha permesso a miliardi di dispositivi privati di condividere pochi indirizzi IPv4 pubblici. IPv6 risolve il problema della scarsità di indirizzi alla radice, ma aggiornare tutta Internet richiede decenni. Per questo oggi i due protocolli sono usati insieme.

<details>
<summary>🃏 <b>Quanti gruppi e quanti bit ha un indirizzo IPv6?</b></summary>
Otto gruppi da 16 bit ciascuno (4 cifre esadecimali per gruppo), per un totale di 128 bit.
</details>

<details>
<summary>🃏 <b>Che cosa sostituisce il broadcast in IPv6?</b></summary>
Il multicast, come l'indirizzo <i>ff02::1</i> che raggiunge tutti i dispositivi del collegamento locale.
</details>

✏️ **Comprimi e controlla (3 min).** Scrivi la forma compressa di `2001:0db8:0000:0000:0042:0000:0000:0001`. Poi spiega in una frase perché `2001:db8::42::1` è sbagliato.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Prima togli gli zeri iniziali di ogni gruppo: <code>2001:db8:0:0:42:0:0:1</code>. Poi ci sono due sequenze di zeri della stessa lunghezza: i gruppi 3–4 e i gruppi 6–7. Se ne sostituisce una sola con <code>::</code>, e la convenzione (RFC 5952) è scegliere la prima: <code>2001:db8::42:0:0:1</code>. Anche <code>2001:db8:0:0:42::1</code> è un indirizzo valido, ma segue meno la convenzione. <code>2001:db8::42::1</code> è sbagliato perché contiene due <code>::</code>: chi legge non può sapere quanti gruppi di zeri vanno al posto del primo <code>::</code> e quanti al posto del secondo.
</details>

## 🧭 La tabella del router

### ✅ Prossimo passo, non destinazione

Ripasso di S2: lo **switch** consegna i frame dentro una rete locale, mentre il **router** collega reti diverse. Il router ha un'**interfaccia** in ciascuna rete a cui è collegato. Un PC che deve uscire dalla propria rete manda i pacchetti all'indirizzo dell'interfaccia del router sulla sua stessa rete: questo indirizzo si chiama **gateway** del PC. Per ogni pacchetto, il router sceglie dove mandarlo leggendo la propria **tabella di instradamento**.

🧪 **Scena (valori inventati):** un router R è collegato a tre reti locali: l'aula (`172.20.1.0/24`), il server (`172.20.2.0/24`) e la segreteria (`172.20.3.0/24`). Inoltre R ha un collegamento `/30` verso il router P del provider, che ha indirizzo `203.0.113.1`. La tabella di R è questa:

| Rete di destinazione | Prefisso | Prossimo passo |
|---|---|---|
| `172.20.1.0` | `/24` | collegata: aula |
| `172.20.2.0` | `/24` | collegata: server |
| `172.20.3.0` | `/24` | collegata: segreteria |
| `0.0.0.0` | `/0` | `203.0.113.1` (provider) |

Nelle prime tre righe la rete è **collegata**: R ha un'interfaccia dentro quella rete e consegna il pacchetto direttamente al destinatario. Nell'ultima riga R non conosce la destinazione e manda il pacchetto al provider.

Il **prossimo passo** (*next hop*) è l'indirizzo del router vicino a cui R consegna il pacchetto. Non è la destinazione finale: dopo R, quel router vicino sceglierà a sua volta il passo successivo. <u>Un router non conosce tutta Internet: conosce solo le righe della propria tabella.</u>

### 🔍 Quando due righe corrispondono

Per ogni pacchetto il router segue tre passi:
1. Cerca nella tabella tutte le righe il cui prefisso contiene l'indirizzo di destinazione del pacchetto.
2. Fra queste sceglie la riga con il prefisso più lungo.
3. Manda il pacchetto al prossimo passo indicato da quella riga (oppure lo consegna direttamente, se la rete è collegata).

Per esempio, l'indirizzo `172.20.2.9` appartiene sia a `172.20.2.0/24` sia a `0.0.0.0/0`. <u>Il router sceglie la riga con il prefisso più lungo</u> (*longest prefix match*): qui `/24`. Il motivo è che un prefisso più lungo descrive una rete più piccola, quindi dà un'informazione più precisa sulla destinazione.

<details>
<summary>🃏 <b>Qual è la differenza di ruolo fra switch e router?</b></summary>
Lo switch collega dispositivi della stessa rete locale. Il router collega reti diverse e sceglie la strada fra loro.
</details>

<details>
<summary>🃏 <b>Quale riga sceglie il router se sia /16 sia /24 contengono la destinazione?</b></summary>
Sceglie la riga /24, perché ha il prefisso più lungo e quindi descrive la rete più piccola e più precisa.
</details>

✏️ **Prevedi la riga (2 min).** Usa la tabella di R qui sopra. Scrivi prima quale riga sceglie R per un pacchetto diretto a `172.20.3.200` e quale per un pacchetto diretto a `172.20.9.15`. Poi verifica la tua previsione con i tre passi.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Per <code>172.20.3.200</code>: la rete <code>172.20.3.0/24</code> contiene tutti gli indirizzi da <code>172.20.3.0</code> a <code>172.20.3.255</code>, quindi corrisponde, e corrisponde anche <code>0.0.0.0/0</code>. R sceglie <code>/24</code>, il prefisso più lungo, e consegna il pacchetto direttamente nella segreteria. Per <code>172.20.9.15</code>: nessuna delle tre reti collegate contiene questo indirizzo, perché le loro destinazioni iniziano con <code>172.20.1</code>, <code>172.20.2</code> e <code>172.20.3</code>. Corrisponde solo <code>0.0.0.0/0</code>, quindi R manda il pacchetto al provider, a <code>203.0.113.1</code>.
</details>

## 🛣️ Rotte statiche e default route

### ✅ Controllo del prossimo passo e 0.0.0.0/0

Ripasso di S3: una **rotta statica** è una riga della tabella che una persona scrive a mano. Contiene la rete di destinazione, il prefisso e il prossimo passo. Un collegamento punto-punto fra due router usa di solito una rete **`/30`**, che ha 4 indirizzi in tutto e 2 utilizzabili: uno per ciascun router.

<img src="Allegati/nov-dic-s3-topologia-sedi-abc.svg" width="760" alt="Topologia delle sedi A, B e C con router e collegamenti /30">

*Topologia delle sedi A (`192.168.80.0/27`), B (`192.168.80.32/28`) e C (`192.168.80.48/29`), unite dai collegamenti `/30` A-B (`.56/30`: A `.57`, B `.58`) e B-C (`.60/30`: B `.61`, C `.62`).*

Attenzione: questa è la topologia della dispensa S3 (A, B e C in fila: A–B e B–C). Non è il caso di S4, dove A, B e C sono collegati a triangolo e con costi diversi. Nei due casi le lettere indicano sedi diverse.

✅ **Controllo fondamentale:** <u>il prossimo passo di una rotta deve essere l'indirizzo di un router vicino, che si trova su una rete collegata direttamente al router che scrive la riga.</u> Esempio: per raggiungere la sede C, il router A scrive come prossimo passo `.58`. Il router A vede `.58` sul collegamento A–B, e `.58` è l'interfaccia del router B. A non può scrivere `.62`, perché `.62` sta sul collegamento B–C e A non vi è collegato. A non può scrivere neanche `.57`, perché `.57` è l'indirizzo di A stesso.

La **rotta predefinita** (`0.0.0.0/0` in IPv4, `::/0` in IPv6) ha prefisso `/0`: ogni indirizzo corrisponde a questa riga. Ma ha il prefisso più corto possibile, quindi il router la sceglie **solo quando nessuna riga più specifica contiene l'indirizzo di destinazione**: è l'ultima risorsa.

### 🔍 Ping, traceroute e il limite statico

- **Ping** invia un messaggio di prova e aspetta la risposta. Funziona solo se esistono sia la rotta di **andata** sia quella di **ritorno** (e nessun firewall blocca il messaggio).
- **Traceroute** elenca i router che il pacchetto attraversa, uno dopo l'altro. Se la strada si interrompe, l'ultimo router elencato è un indizio su dove cercare il problema. Non è una prova certa: un router può non rispondere, e il guasto può trovarsi anche sul percorso di ritorno.
- Il comando si chiama `tracert` su Windows e `traceroute` su Linux e macOS.
- **Limite delle rotte statiche:** in una rete grande, o dove i guasti sono frequenti, riscrivere a mano le righe su decine di router richiede molto tempo e porta facilmente a errori.

<details>
<summary>🃏 <b>Perché un ping può fallire anche se la rotta di andata sul primo router è giusta?</b></summary>
Perché la risposta deve tornare indietro: serve una strada valida anche nel verso di ritorno. Oppure un firewall blocca il messaggio.
</details>

✏️ **Scrivi la riga (4 min).** Guarda la topologia delle sedi A–B–C di S3. Scrivi la rotta statica che serve sul router C per raggiungere la sede A: rete di destinazione, prefisso e prossimo passo. Poi verifica che il prossimo passo sia su una rete collegata direttamente a C.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Rete di destinazione <code>192.168.80.0</code>, prefisso <code>/27</code>, prossimo passo <code>.61</code>. Ragionamento: per andare da C ad A, i pacchetti devono prima passare dal router B. C è collegato a B tramite la rete <code>.60/30</code>, dove C ha <code>.62</code> e B ha <code>.61</code>. Il prossimo passo è quindi <code>.61</code>, l'interfaccia di B, che C vede direttamente. Controllo: <code>.61</code> appartiene a <code>.60/30</code>, una rete collegata a C, e non è l'indirizzo di C (<code>.62</code>). Se invece avessimo scritto <code>.58</code> o <code>.57</code>, sarebbe un errore, perché sono indirizzi su una rete a cui C non è collegato.
</details>

## 🔄 Routing dinamico: passaparola o mappa

### ✅ Distance Vector

Ripasso di S4: nel **routing dinamico** i router usano un protocollo per scambiarsi messaggi e aggiornare da soli le tabelle quando la rete cambia. Esistono due metodi. Nel primo i router si passano la voce («passaparola») delle distanze: è il Distance Vector. Nel secondo i router costruiscono una mappa: è il Link State.

Riprendiamo il caso di S4: le tre sedi A (Vigevano), B (Mortara) e C (Pavia), con i collegamenti A–B di costo 1, B–C di costo 2 e A–C di costo 5, e la LAN `192.168.30.0/24` collegata a C.

Nel **Distance Vector** ogni router manda ai propri vicini una lista di destinazioni con il costo che pensa di avere per raggiungerle. Un router non ricostruisce la mappa completa della rete. Per ogni destinazione somma il costo del collegamento fino a ciascun vicino e la distanza che quel vicino annuncia, poi sceglie l'offerta con il totale più basso. Il vicino che ha mandato l'offerta scelta diventa il prossimo passo (*next hop*). Esempio: B annuncia ad A «LAN, costo 2». A somma 1 + 2 = 3 e usa B come prossimo passo.

### ✅ Link State

Nel **Link State** ogni router annuncia a tutti gli altri i propri collegamenti diretti e i loro costi. Non annuncia la propria tabella. Ogni router, con gli annunci ricevuti, ricostruisce la stessa mappa della rete in esame. Poi ogni router calcola da solo i percorsi a costo minore partendo da sé stesso. Per questo le mappe sono uguali ma le tabelle sono diverse: ogni router parte da un punto diverso.

### 🔍 Costi e convergenza

Il **costo** è un numero che i router usano per confrontare i percorsi. Nel caso di S4, per andare da A alla LAN ci sono due percorsi. Il percorso A–C costa 5. Il percorso A–B–C costa 1 + 2 = 3, quindi A sceglie di passare da B ($3 < 5$). Il costo non misura la velocità.

La **convergenza** è il processo con cui, dopo un cambiamento della rete, i router aggiornano le proprie informazioni finché le tabelle sono di nuovo coerenti e non cambiano più. Non è istantanea. Mentre i router si aggiornano, alcuni possono ancora usare informazioni vecchie: per esempio un pacchetto può rimbalzare fra due router. Questo può succedere sia nel Distance Vector sia nel Link State.

### 🤓 Nomi reali

**RIP** (*Routing Information Protocol*) è un esempio di protocollo Distance Vector. **OSPF** (*Open Shortest Path First*) è un esempio di protocollo Link State. Li conosciamo solo per nome, senza i comandi di configurazione.

<details>
<summary>🃏 <b>Qual è la differenza chiave fra ciò che sa un router Distance Vector e un router Link State?</b></summary>
Un router Distance Vector conosce i propri collegamenti diretti e le distanze annunciate dai vicini. Un router Link State, con gli annunci ricevuti, ricostruisce la mappa dei collegamenti della rete in esame.
</details>

✏️ **Prevedi il guasto (3 min).** Considera il caso di S4: A–B costa 1, B–C costa 2, A–C costa 5, e la LAN è collegata a C. Si interrompe il collegamento B–C. Dopo la convergenza, quale percorso sceglie A per raggiungere la LAN, e con quale costo?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Senza B–C, il percorso A–B–C non esiste più. Resta solo il collegamento diretto A–C, quindi A sceglie A–C con costo 5 (5 + 0 per il tratto fino alla LAN), e il prossimo passo diventa C. Nel Distance Vector A arriva a questa scelta quando riceve da B l'annuncio che la LAN non è più raggiungibile da lui. Nel Link State A arriva alla stessa scelta quando riceve l'annuncio che B non è più collegato a C, e ricalcola. Nello stesso modo B finisce per passare da A, con costo 1 + 5 = 6. Prima che tutti i router si siano aggiornati, un pacchetto può comunque andare perso o rimbalzare.
</details>

## 🔁 Mazzo mescolato ed esercizi

Qui le flashcard coprono **tutto il bimestre** (S1–S4) e tutti i livelli (✅, 🔍, 🤓). Sono **mescolate fuori ordine**, come succede davanti a un problema vero. Prima di aprire ogni carta, riconosci di quale argomento parla e rispondi a voce.

<details>
<summary>🃏 <b>Un router con sole rotte statiche si accorge da solo se cade un collegamento due salti più avanti?</b></summary>
No. La riga statica resta scritta uguale e continua a mandare i pacchetti verso la strada interrotta. Il router si accorge solo dei guasti ai propri collegamenti.
</details>

<details>
<summary>🃏 <b>Quante volte puoi usare il simbolo <code>::</code> dentro uno stesso indirizzo IPv6, e perché?</b></summary>
Una volta sola. Con due <code>::</code> non si saprebbe quanti gruppi di zeri sostituisce il primo e quanti il secondo.
</details>

<details>
<summary>🃏 <b>Che cos'è il gateway predefinito configurato su un PC?</b></summary>
È l'indirizzo dell'interfaccia del router sulla stessa rete locale del PC. Il PC manda a questo indirizzo tutti i pacchetti destinati a reti diverse dalla propria.
</details>

<details>
<summary>🃏 <b>Che cosa significa convergenza nel routing dinamico?</b></summary>
È il processo con cui, dopo un cambiamento o un guasto, i router aggiornano le tabelle finché non cambiano più. Anche a convergenza finita le tabelle non sono uguali fra loro: ogni router ha la propria.
</details>

<details>
<summary>🃏 <b>Quale tipo di indirizzo IPv6 inizia con <code>fe80</code>, e fin dove può viaggiare?</b></summary>
È un indirizzo <i>link-local</i> (<code>fe80::/10</code>). Vale solo sul collegamento locale (cavo o Wi-Fi) e il router non lo inoltra su altre reti.
</details>

<details>
<summary>🃏 <b>Sul router A (collegato a <code>.56/30</code> con indirizzo <code>.57</code>, vicino B a <code>.58</code>), perché <code>.57</code> non può essere il prossimo passo di una rotta?</b></summary>
Perché <code>.57</code> è l'indirizzo del router A stesso. Il prossimo passo deve essere l'indirizzo del router vicino, cioè <code>.58</code>.
</details>

<details>
<summary>🃏 <b>Che cosa si scambiano due router Link State, a differenza di due router Distance Vector?</b></summary>
Si scambiano annunci sui propri collegamenti attivi e sui relativi costi. Due router Distance Vector si scambiano invece le distanze verso le destinazioni, non i collegamenti.
</details>

<details>
<summary>🃏 <b>Come si scrive la rotta predefinita in IPv4 e come si scrive in IPv6?</b></summary>
<code>0.0.0.0/0</code> in IPv4 e <code>::/0</code> in IPv6. In entrambi i casi il prefisso <code>/0</code> significa che nessun bit deve coincidere, quindi ogni indirizzo corrisponde a questa riga.
</details>

<details>
<summary>🃏 <b>Che cosa indica il prefisso <code>2001:db8::/32</code>?</b></summary>
È un blocco riservato alla documentazione e agli esempi didattici. Non viene assegnato a reti vere su Internet.
</details>

<details>
<summary>🃏 <b>Un pacchetto per <code>192.168.80.50</code> trova nella tabella sia <code>192.168.80.48/29</code> sia <code>0.0.0.0/0</code>: quale riga usa il router e perché?</b></summary>
Usa <code>192.168.80.48/29</code>, perché ha il prefisso più lungo: 29 bit coincidenti descrivono una rete più precisa di 0 bit.
</details>

<details>
<summary>🃏 <b>Che differenza c'è fra ciò che ti dice un <code>ping</code> fallito e ciò che ti mostra un <code>traceroute</code>?</b></summary>
Il <code>ping</code> fallito dice solo che la risposta non è tornata. Il <code>traceroute</code> elenca i router raggiunti lungo la strada e dà un indizio su dove il viaggio si ferma. L'indizio non è una prova certa.
</details>

<details>
<summary>🃏 <b>Quante cifre esadecimali formano un gruppo intero di un indirizzo IPv6, e quanti bit vale ogni cifra?</b></summary>
Un gruppo ha quattro cifre esadecimali e ogni cifra vale 4 bit, quindi un gruppo vale 16 bit.
</details>

<details>
<summary>🃏 <b>Perché dopo un guasto possono circolare «notizie vecchie» nel routing dinamico?</b></summary>
Perché le informazioni passano da un router all'altro, e questo richiede tempo. Finché l'aggiornamento non è arrivato, un router può continuare a usare dati vecchi. Succede con il Distance Vector e anche con il Link State.
</details>

<details>
<summary>🃏 <b>Che cosa fa IANA e quale evento storico è avvenuto nel 2011?</b></summary>
IANA distribuisce i grandi blocchi di indirizzi IP. Nel 2011 ha assegnato gli ultimi grandi blocchi IPv4 che aveva ancora a disposizione.
</details>

<details>
<summary>🃏 <b>Quanti indirizzi utili offre un collegamento <code>/30</code> fra due router, e perché si usa proprio quel prefisso?</b></summary>
Offre 2 indirizzi utili su 4 totali, perché due indirizzi sono riservati alla rete e al broadcast. Servono esattamente due indirizzi, uno per ciascuna interfaccia dei due router, quindi non si spreca nulla.
</details>

<details>
<summary>🃏 <b>🤓 Quali sono i nomi di un protocollo reale Distance Vector e di uno Link State?</b></summary>
<i>RIP</i> è un protocollo Distance Vector e <i>OSPF</i> è un protocollo Link State.
</details>

<details>
<summary>🃏 <b>È vero che la rotta predefinita <code>0.0.0.0/0</code> contiene l'elenco di tutta Internet?</b></summary>
No. La rotta predefinita dice solo a quale vicino consegnare i pacchetti che non corrispondono a nessuna riga più specifica della tabella.
</details>

<details>
<summary>🃏 <b>Che cosa significa che un indirizzo IPv6 inizia con <code>2</code> o <code>3</code> (blocco <code>2000::/3</code>)?</b></summary>
Che è un indirizzo <i>globale unicast</i>, cioè unico nel mondo e instradabile su Internet.
</details>

<details>
<summary>🃏 <b>🤓 Come si chiamavano gli antenati dei router nella prima rete ARPANET del 1969, e come si scrive il loopback in IPv6?</b></summary>
Gli antenati dei router si chiamavano <i>IMP</i> (Interface Message Processor); il loopback in IPv6 si scrive <code>::1</code>.
</details>

<details>
<summary>🃏 <b>In una rete con prefisso <code>2001:db8:4f2a:17::/64</code>, quanti host ci stanno: 64 o molti di più?</b></summary>
Molti di più: <code>/64</code> lascia 64 bit per le interfacce, cioè $2^{64}$ indirizzi (circa 18 miliardi di miliardi).
</details>

---

### Esercizi graduati (riconosci tu il metodo)

Prima di cominciare, guarda i dati e chiediti che cosa ti viene chiesto: leggere un indirizzo IPv6, scegliere una riga della tabella, completare una rotta statica oppure ragionare su un guasto?

✏️ **Base (5 min).** Hai tre indirizzi IPv6: `2001:0db8:0000:0000:0000:0000:0010:00a0`, `fe80:0000:0000:0000:0200:5eff:fe00:0102` e `ff02:0000:0000:0000:0000:0000:0000:0001`. Per ciascuno scrivi la forma compressa e indica il tipo (globale unicast, link-local o multicast). Poi indica quali di questi indirizzi un router **non** inoltra verso Internet.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Primo indirizzo: <code>2001:db8::10:a0</code>. Inizia per <code>2</code>, quindi è di tipo globale unicast (in questo caso è un indirizzo di documentazione, usato per gli esempi). Secondo: <code>fe80::200:5eff:fe00:102</code>. Inizia per <code>fe80</code>, quindi è link-local. Terzo: <code>ff02::1</code>. Inizia per <code>ff</code>, quindi è multicast e raggiunge tutti i dispositivi del collegamento locale. Il router non inoltra verso Internet il secondo, perché i link-local valgono solo sul collegamento locale. Non inoltra neppure il terzo, perché <code>ff02</code> indica un multicast limitato al collegamento locale. Il primo, in una rete vera, sarebbe invece instradabile.
</details>

✏️ **Medio (8 min).** Guarda la topologia delle sedi A–B–C di S3, mostrata sopra. Sul router B un tecnico ha configurato solo queste tre righe: `192.168.80.32/28` (collegata), `192.168.80.56/30` (collegata) e `192.168.80.60/30` (collegata). Un PC della sede A (`192.168.80.10`) lancia un `traceroute` verso `192.168.80.50`, che si trova nella sede C. Sul router A le rotte ci sono tutte. 1) A quale indirizzo si ferma il `traceroute`? 2) Scrivi le due rotte statiche che mancano sul router B, quella verso la sede A e quella verso la sede C: per ciascuna indica rete, prefisso e prossimo passo.

<details>
<summary>🃏 <b>Soluzione</b></summary>
1) Il pacchetto passa dal router A, che ha la rotta giusta, e arriva al router B tramite il collegamento <code>.56/30</code>. B riceve il pacchetto sull'interfaccia <code>.58</code>. B non ha nessuna riga che contenga <code>192.168.80.50</code> e non ha una rotta predefinita, quindi scarta il pacchetto. Il traceroute si ferma al router B, il cui indirizzo è di solito <code>.58</code>. Questo è un indizio che il problema si trova su B, non una prova certa. 2) Verso la sede A: rete <code>192.168.80.0</code>, prefisso <code>/27</code>, prossimo passo <code>.57</code> (interfaccia di A sul collegamento A–B, che B vede direttamente). Verso la sede C: rete <code>192.168.80.48</code>, prefisso <code>/29</code>, prossimo passo <code>.62</code> (interfaccia di C sul collegamento B–C). La rotta verso A serve anche per le risposte: senza di essa B non potrebbe rispondere al PC della sede A.
</details>

✏️ **Avanzato (10 min).** Tre router X, Y e Z sono collegati a triangolo. Il collegamento X–Y ha costo 2, il collegamento Y–Z ha costo 2 e il collegamento diretto X–Z ha costo 7. Dietro Z c'è una rete di destinazione.
1. Con tutti i collegamenti funzionanti, quale prossimo passo scrive X nella propria tabella per raggiungere la rete dietro Z, e con quale costo totale?
2. Il cavo Y–Z si interrompe. In tre frasi, una per ciascun metodo, spiega che cosa succede dopo il taglio se la rete usa rotte statiche, Distance Vector oppure Link State. Per i due metodi dinamici indica anche quali informazioni usano i router, e ricorda che entrambi hanno bisogno di tempo per convergere.

<details>
<summary>🃏 <b>Soluzione</b></summary>
1) X confronta due percorsi: X–Z costa 7, mentre X–Y–Z costa 2 + 2 = 4. Sceglie il secondo, quindi il prossimo passo è Y e il costo totale è 4. 2) Rotte statiche: X continua a mandare i pacchetti a Y. Y ha perso il collegamento con Z e non ha un'alternativa configurata, quindi scarta i pacchetti, anche se il collegamento X–Z esiste ancora. Distance Vector: Y annuncia a X che la rete dietro Z non è più raggiungibile da lui, e X sceglie il collegamento diretto con Z, costo 7. Y a sua volta passa da X, con costo 2 + 7 = 9. I router usano le distanze annunciate dai vicini. Link State: Y e Z annunciano che il loro collegamento non esiste più, e ogni router toglie Y–Z dalla mappa e ricalcola. X sceglie X–Z, costo 7, e Y sceglie Y–X–Z, costo 9. I router usano gli annunci sui collegamenti. In entrambi i metodi dinamici l'aggiornamento richiede tempo: nel frattempo alcuni pacchetti possono andare persi o rimbalzare.
</details>

## 🩹 Recupero: dove riprendere

Il recupero non è un voto: serve a capire da quale punto ripartire. Se un passaggio non ti torna, cerca nella tabella qui sotto il tuo dubbio e riprendi la dispensa indicata.

| Se ti blocchi su questo punto... | Riprendi |
|---|---|
| comprimere un IPv6, usare `::` o riconoscere `fe80::/10` e `ff02::1` | [S1 - IPv6](./%28STU%29%204DI%20nov-dic%20S1%20-%20IPv6.md) |
| distinguere switch, gateway e router o scegliere la riga con il prefisso più lungo | [S2 - Router e tabelle di routing](./%28STU%29%204DI%20nov-dic%20S2%20-%20Router%20e%20tabelle%20di%20routing.md) |
| scrivere il prossimo passo su un `/30`, usare `0.0.0.0/0` o leggere un `traceroute` | [S3 - Routing statico](./%28STU%29%204DI%20nov-dic%20S3%20-%20Routing%20statico.md) |
| distinguere *Distance Vector* e *Link State*, costi e convergenza | [S4 - Introduzione al routing dinamico](./%28STU%29%204DI%20nov-dic%20S4%20-%20Introduzione%20al%20routing%20dinamico.md) |
| leggere quanti indirizzi contiene un prefisso IPv4 (`/27`, `/29`, `/30`) | [S5 sett-ott - CIDR e intervalli](../1%20SETT-OTT/%28STU%29%204DI%20sett-ott%20S5%20-%20CIDR%20e%20intervalli.md) |

## 🔧 In laboratorio

🔧 Topologie, tabelle di routing e indirizzi IPv6 si provano su Packet Tracer durante le ore di laboratorio: qui ragioniamo su carta, senza comandi CLI e senza consegne.

## 📚 Fonti e risorse

- RFC 4291 (indirizzamento IPv6), RFC 5952 (compressione `::`), RFC 3849 (prefisso `2001:db8::/32`), RFC 8200 (IPv6): <https://www.rfc-editor.org/>.
- RFC 1812 (requisiti per i router IPv4), RFC 1058 (RIP) e RFC 2328 (OSPF): <https://www.rfc-editor.org/>.
- Storia di ARPANET e primo messaggio del 29 ottobre 1969: <https://en.wikipedia.org/wiki/ARPANET>.
- Schema topologia sedi A, B e C (`Allegati/nov-dic-s3-topologia-sedi-abc.svg`): schema originale per queste dispense, con valori inventati.

---

⬅️ [S4](./%28STU%29%204DI%20nov-dic%20S4%20-%20Introduzione%20al%20routing%20dinamico.md) · 🏠 [Indice](../README.md)

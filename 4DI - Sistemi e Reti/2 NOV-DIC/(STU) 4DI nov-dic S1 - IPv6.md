🏠 [Indice](../README.md) · [S2](./%28STU%29%204DI%20nov-dic%20S2%20-%20Router%20e%20tabelle%20di%20routing.md) ➡️

# 🌐 IPv6

**Libro:** Unità 4, pagina 158

**4DI · Novembre-Dicembre · S1 · Teoria**

⏱️ **Tempo di studio: circa 40 minuti.** ✅ essenziale: 25 min. 🔍 per il voto alto: 15 min. 🤓 si può saltare. Nessun compito obbligatorio a casa.

> **Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo · 📜 storia · ⚙️ come si legge · 🧪 esempio · ⚠️ errore comune · 🧠 da ricordare · ✏️ da fare · 🎮 interazione · 🔧 In laboratorio · 🃏 flashcard (rispondi a voce, poi apri)

<img src="Allegati/4di-nov-dic-s1-ipv6-mappa-1.svg" alt="Mappa mentale: 🌐 IPv6" width="100%">

🧪 **Il caso.** Il supporto tecnico ti chiede l'indirizzo del PC. Nelle impostazioni trovi sia `192.168.1.25` sia un indirizzo con lettere e due punti: non sono due modi di scrivere lo stesso numero, ma **IPv4 e IPv6**. Un dispositivo può usare entrambe le versioni: si chiama **dual-stack**. Non tutte le reti le offrono entrambe.

Alla fine saprai leggere un IPv6, riconoscere due scritture dello stesso indirizzo e capire se vale solo nella rete locale. Gli indirizzi del caso sono inventati; `2001:db8::/32` è il blocco riservato agli esempi, non da usare su Internet.

## 📜 Lo spazio di IPv4 finisce

### ✅ 32 bit non bastano più
#fatto👍 

Un indirizzo IPv4 ha 32 bit (lo abbiamo visto in S3 di sett-ott). Con 32 bit ci sono 2^32 = 4 294 967 296 indirizzi: circa **4,3 miliardi**.

Non tutti questi valori sono assegnabili come indirizzi pubblici: esistono blocchi privati, riservati e destinazioni speciali. Nel **2011 si esaurisce la riserva centrale IANA** dei blocchi IPv4 da distribuire agli enti regionali. Non significa che gli indirizzi già assegnati smettano di funzionare: significa che non si possono continuare a distribuire nuovi blocchi come prima.

**IANA** (*Internet Assigned Numbers Authority*) è l'ente che distribuisce i grandi blocchi di indirizzi. Come un ufficio che assegna i numeri civici ai comuni: quando finiscono i numeri, il comune nuovo non ne riceve altri.

✏️ **Prevedi (1 min).** Otto miliardi di persone, ognuna con tre dispositivi connessi. Bastano 4,3 miliardi di indirizzi IPv4? Scrivi la risposta prima di proseguire.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Servirebbero 8 × 3 = 24 miliardi di indirizzi, più di 4,3 miliardi. Il confronto spiega perché un IPv4 pubblico diverso per ogni dispositivo non basta; non significa che ogni dispositivo debba averne uno esclusivo, perché esiste il NAT.
</details>

<details>
<summary>🃏 <b>Quanti indirizzi IPv4 esistono?</b></summary>
Circa 4,3 miliardi, cioè 2^32.
</details>
<details>
<summary>🃏 <b>Che cosa fa IANA?</b></summary>
Distribuisce i grandi blocchi di indirizzi IP agli enti che li assegnano.
</details>

### 🔍 Il NAT tiene in vita IPv4
#fatto👍 

**NAT** (*Network Address Translation*, traduzione degli indirizzi) permette, nel caso domestico più comune, di condividere un IPv4 pubblico fra dispositivi con indirizzi privati. È il meccanismo già incontrato a settembre-ottobre.

🧪 Il telefono `192.168.1.25` chiede una pagina web. Il router cambia l'indirizzo di partenza in quello pubblico, per esempio `203.0.113.7` (valore inventato), e ricorda chi ha chiesto che cosa. Quando la risposta torna, la rimette al telefono giusto.

⚠️ Il NAT riduce la richiesta di indirizzi pubblici, ma non allarga lo spazio IPv4: mantiene associazioni per le comunicazioni in corso e può complicare i collegamenti avviati dall'esterno. IPv6 affronta invece la scarsità aumentando i bit dell'indirizzo. Le due versioni convivono: un programma e la rete devono supportare quella usata.

<details>
<summary>🃏 <b>Che cosa fa il NAT?</b></summary>
Il router traduce gli indirizzi privati dei dispositivi in un indirizzo pubblico.
</details>
<details>
<summary>🃏 <b>Perché il NAT è un rattoppo e non una cura?</b></summary>
Non aumenta gli indirizzi: li condivide, e rende più difficile farsi raggiungere da fuori.
</details>

### 🤓 Dove nasce IPv6
#fatto👍 

Nel 1995 l'IETF, il gruppo che scrive gli standard di Internet, pubblica la prima specifica di IPv6. La versione in uso oggi è l'**RFC 8200** del 2017. Il numero sale da 4 a 6 perché il 5 era già stato usato per un protocollo sperimentale.

Una **RFC** (*Request for Comments*) è un documento tecnico della serie usata per pubblicare specifiche e altri testi di Internet; non tutte le RFC sono standard.

Il 6 giugno 2012 avviene il *World IPv6 Launch*: grandi fornitori attivano IPv6 in modo permanente. Da allora il meme «IPv6 arriverà l'anno prossimo» fa sorridere, ma convive con IPv4: oggi vanno avanti insieme.

<details>
<summary>🃏 <b>Perché IPv6 si chiama così?</b></summary>
Perché è la sesta versione di IP: il numero 5 era già usato per un protocollo sperimentale.
</details>

✏️ **Esercizio (2 min).** Scrivi in una frase che cosa succede se una rete finisce gli indirizzi IPv4, e quale rattoppo usa.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Se non ha abbastanza IPv4 pubblici per i propri dispositivi, una rete può condividere quelli disponibili mediante NAT e usare indirizzi privati all'interno; il NAT non crea nuovi indirizzi pubblici.
</details>

## 🔢 Scrivere un indirizzo IPv6

### ✅ 128 bit in otto gruppi
#fatto👍 

IPv6 usa **128 bit**. Il numero di indirizzi è 2^128: un numero con 39 cifre, circa 3,4 × 10^38.

Per scriverlo si usano **otto gruppi** di 16 bit. Ogni gruppo si scrive in **esadecimale**: un sistema a 16 cifre (0-9, poi a-f). Una cifra esadecimale vale 4 bit: `f` vale 15, cioè `1111` in binario.

🧪 `2001:0db8:0000:0000:0000:0000:0000:0001`: otto gruppi, separati da due punti.

⚙️ Quattro cifre esadecimali fanno un gruppo di 16 bit. Otto gruppi fanno 128 bit.

<details>
<summary>🃏 <b>Quanti bit ha un indirizzo IPv6?</b></summary>
128 bit, scritti in otto gruppi.
</details>
<details>
<summary>🃏 <b>Quanti bit copre una cifra esadecimale?</b></summary>
4 bit: per esempio `f` vale 15, cioè `1111`.
</details>

### ✅ Compressione con ::
#fatto👍 

Otto gruppi sono lunghi da scrivere. Due regole lo accorciano:

1. Togli gli zeri iniziali di ogni gruppo: `0db8` diventa `db8`, `0000` diventa `0`.
2. Una sola sequenza di gruppi tutti a zero si sostituisce con `::`.

**Per una scrittura uniforme e più corta** si comprime la sequenza più lunga; a parità si sceglie la prima da sinistra. Un solo gruppo `0` si lascia scritto. Sono regole della forma raccomandata: altre scritture possono comunque rappresentare lo stesso indirizzo.

⚠️ Togli soltanto gli zeri **iniziali**: `0042` → `42`, ma `4020` resta `4020`. Cancellare lo zero interno cambia il numero.

🧪 `2001:0db8:0000:0000:0000:0000:0000:0001` → `2001:db8:0:0:0:0:0:1` → `2001:db8::1`

Nell'ultimo passaggio `::` vale cinque gruppi a zero: otto gruppi meno i tre che restano (`2001`, `db8`, `1`).

<img src="Allegati/s1-ipv6-otto-caselle.svg" width="740" alt="Un indirizzo in otto caselle: 2001, 0db8, cinque gruppi 0000, 0042. I cinque gruppi zero diventano un solo simbolo doppio due punti: 2001:db8::42.">

*Comprimere è chiudere alcune caselle, non eliminarne i bit: espandendo devono tornare sempre otto gruppi.*

<u>I due punti doppi `::` si usano una sola volta in tutto l'indirizzo.</u>

<details>
<summary>🃏 <b>Che cosa sostituisce il simbolo ::?</b></summary>
Una sola sequenza di gruppi tutti a zero.
</details>

<details>
<summary>🃏 <b>Quante volte si può usare ::?</b></summary>
Una sola volta in tutto l'indirizzo.
</details>

### 🔍 Perché :: si usa una sola volta
#fatto👍 

Immagina un indirizzo `2001:db8::1::5`. Ci sono quattro gruppi scritti e quattro gruppi di zeri da distribuire. Il primo `::` potrebbe avere 1 zero e il secondo 3; oppure 2 e 2; oppure 3 e 1. Non si sa quale sia giusto.

⚠️ Per questo il protocollo vieta un secondo `::`: l'indirizzo deve essere **univoco**, cioè avere una sola lettura possibile.

<details>
<summary>🃏 <b>Perché non si può scrivere 2001:db8::1::5?</b></summary>
Perché non si capisce quanti zeri stanno in ciascun `::`: l'indirizzo sarebbe ambiguo.
</details>

### 🔍 Verifica l'IPv6 del tuo dispositivo
#fatto👍 

**Sul telefono:** apri le impostazioni del Wi-Fi, poi la rete a cui sei connesso. Cerca la voce «IPv6» o «indirizzo IP». Il percorso cambia con il modello e con il sistema. Se trovi solo un indirizzo a quattro gruppi di cifre decimali, come `192.168.1.25`, quella è la versione IPv4: la rete del tuo telefono può non avere IPv6.

**Sul PC:** il comando cambia con il sistema operativo:
- **Windows:** `ipconfig`; cerca «Indirizzo IPv6».
- **Linux:** `ip -6 address`; cerca gli indirizzi `inet6` dell'interfaccia di rete.
- **macOS:** `ifconfig`; cerca gli indirizzi `inet6` dell'interfaccia Wi-Fi, spesso `en0`.

🧪 Esempio inventato, con il prefisso di documentazione: `2001:db8:4f2a:17:5c1e:9d3b:7a20:4e81`. Il tuo indirizzo sarà diverso: questo è solo un modello di come si legge.

🔧 **In laboratorio:** useremo lo stesso comando sui PC della classe. Nessuna consegna.

<details>
<summary>🃏 <b>Quali comandi mostrano gli indirizzi IPv6 su Windows, Linux e macOS?</b></summary>
Windows: `ipconfig`; Linux: `ip -6 address`; macOS: `ifconfig`.
</details>

✏️ **Esercizio (3 min).** Comprimi `2001:0db8:0000:0000:0000:0000:0000:0042`. Poi trova l'errore in `2001:db8::1::5` e spiega in una frase perché è sbagliato.

<details>
<summary>🃏 <b>Soluzione</b></summary>
La forma più corta è <code>2001:db8::42</code>: restano tre gruppi espliciti, quindi <code>::</code> ne sostituisce cinque. In <code>2001:db8::1::5</code> ci sono due sequenze compresse e non si sa come distribuire i quattro gruppi mancanti fra loro.
</details>

🎮 **Il ticket del supporto:** due scritture indicano lo stesso indirizzo? Espandile, confrontale e modifica un gruppo per vedere se cambia anche la rete `/64`.

<iframe src="Allegati/s1-ticket-ipv6.html" title="Confrontare indirizzi IPv6: otto gruppi, compressione e rete /64" width="100%" height="1250" style="border:0;max-width:760px" loading="lazy"></iframe>

🎮 [Apri il ticket IPv6 a pagina intera](https://neeqstock.github.io/dispense-caramuel/4DI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s1-ticket-ipv6.html) — prova anche un doppio `::`: il messaggio spiega perché non può essere interpretato.

## 📐 Prefisso e rete

### ✅ Il prefisso separa rete e host
#fatto👍 

Come in IPv4, il **prefisso** dice quanti bit sono di rete. In IPv6 la rete locale tipica ha prefisso **/64**: i primi 64 bit identificano la rete, gli altri 64 identificano l'interfaccia.

🧪 `2001:db8:4f2a:17::/64` indica la rete che inizia con `2001:db8:4f2a:17`. L'indirizzo `2001:db8:4f2a:17:5c1e:9d3b:7a20:4e81` appartiene a quella rete.

<img src="Allegati/IPv6-address-structure-en.svg" width="640" alt="Struttura generale di un indirizzo IPv6 unicast">

*Struttura generale di un indirizzo IPv6 unicast: prima il prefisso di rete, poi l'identificatore dell'interfaccia.*

Un operatore (ISP) di solito assegna un blocco più grande (per esempio un prefisso `/48` o `/56`), e la rete di casa ne prende un `/64`. Sono valori tipici, non regole fisse.

<details>
<summary>🃏 <b>Quanti bit ha il prefisso di una rete locale tipica?</b></summary>
64, cioè /64.
</details>
<details>
<summary>🃏 <b>Quali bit indicano la rete in 2001:db8:4f2a:17::/64?</b></summary>
I primi 64 bit, cioè i primi quattro gruppi: 2001, db8, 4f2a e 17.
</details>

### 🔍 Perché /64 per la rete locale

Con /64 restano 64 bit per le interfacce. È una scelta standard: lascia spazio a tantissimi dispositivi, e permette ai dispositivi di costruirsi da soli il proprio indirizzo partendo dal prefisso. È la prassi comune, non un obbligo dell'intero protocollo.

⚠️ `/64` non vuol dire «64 host». Vuol dire 64 bit di rete. Gli indirizzi disponibili in una rete /64 sono 2^64, circa 18 miliardi di miliardi.

<details>
<summary>🃏 <b>Quanti indirizzi ci sono in una rete /64?</b></summary>
2^64, circa 18 miliardi di miliardi.
</details>

### 🤓 Quanto spazio aggiunge IPv6

Il confronto utile non è «quattro volte gli indirizzi»: passare da 32 a 128 bit moltiplica le possibilità per **2^96**, perché ogni bit aggiunto raddoppia lo spazio.

Nel blocco `2000::/3`, usato per le normali assegnazioni globali unicast, sono fissati 3 bit su 128: comprende **un ottavo** dello spazio totale. Vi stanno `2^(64 − 3) = 2^61` prefissi `/64`. È un'enorme disponibilità, non una promessa di risorse infinite: anche in IPv6 occorre pianificare le assegnazioni. Gli altri blocchi comprendono anche usi speciali, non sono tutti una riserva libera.

<img src="Allegati/xkcd-865-nanobots.png" width="740" height="251" alt="Vignetta Nanobots di xkcd: una battuta sulle dimensioni dello spazio di indirizzamento IPv6.">

*Vignetta **xkcd #865** (*Nanobots*), di Randall Munroe, licenza CC BY-NC 2.5. Una battuta sull'idea di esaurire perfino IPv6: non una dimostrazione fisica. In inglese, un minuto di lettura.*

<details>
<summary>🃏 <b>🤓 Passare da 32 a 128 bit quadruplica gli indirizzi?</b></summary>
No: ogni bit raddoppia le possibilità, quindi 96 bit in più moltiplicano lo spazio per 2^96.
</details>

✏️ **Esercizio (1 min).** Perché si dice "un ottavo", nel testo sopra?

<details>
<summary>🃏 <b>Soluzione</b></summary>
Il prefisso <code>/3</code> fissa tre bit: delle 2^3 = 8 combinazioni possibili per quei bit ne seleziona una. Non significa che tutto il resto sia spazio libero assegnabile allo stesso uso.
</details>

✏️ **Esercizio (2 min).** Scrivi la rete di `2001:db8:4f2a:17:5c1e:9d3b:7a20:4e81/64`. Sottolinea i gruppi che fanno parte della rete e cerchia quelli che identificano l'interfaccia.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Rete <code>2001:db8:4f2a:17::/64</code>. I primi quattro gruppi (<code>2001:db8:4f2a:17</code>) sono i 64 bit di rete; gli ultimi quattro (<code>5c1e:9d3b:7a20:4e81</code>) identificano l'interfaccia. Per scrivere il prefisso di rete si azzerano questi ultimi 64 bit.
</details>

## 🧭 Tre tipi di indirizzo

Un'interfaccia può avere più indirizzi IPv6 con compiti diversi. Le prime cifre aiutano a riconoscerli: un indirizzo per comunicare oltre la rete locale, uno valido solo sul collegamento e indirizzi di gruppo. **Avere IPv6 non implica avere già un indirizzo globale o una connessione Internet funzionante.**

### ✅ Globale unicast: l'indirizzo pubblico

**Unicast** indica una singola interfaccia. Un indirizzo **globale unicast** è destinato alla comunicazione oltre il collegamento locale, anche su Internet. Le normali assegnazioni attuali sono nel blocco `2000::/3`, riconoscibile dall'iniziale `2` o `3`. Il blocco contiene anche eccezioni riservate, come quello dei nostri esempi.

**Che cosa ci fa davvero il tuo dispositivo:**
- **Navigare:** se rete e servizio supportano IPv6, il dispositivo può usarlo per raggiungere il server; altrimenti può usare IPv4, se disponibile.
- **Ospitare un servizio:** un server può avere un proprio indirizzo globale senza condividere quello del router tramite NAT. Ma deve esistere una rotta e il **firewall**, cioè il filtro del traffico, deve consentire la comunicazione.

<u>Un indirizzo globale non è un permesso d'ingresso: indirizzamento, instradamento e filtri sono tre cose diverse.</u>

🧪 `2001:db8::1` ha la forma usata per gli esempi globali unicast, ma **non è un indirizzo pubblico operativo**: la RFC 3849 riserva `2001:db8::/32` alla documentazione. È una scelta degli standard tecnici, non una legge.

Come un numero di telefono internazionale: è unico nel mondo, ma da solo non dice in quale città si trova la persona; servono i router per instradare la chiamata.

<details>
<summary>🃏 <b>Che cosa vuol dire globale unicast?</b></summary>
Un indirizzo per una singola interfaccia, destinato alla comunicazione globale; raggiungerlo richiede anche rotte e filtri adeguati. <i>2001:db8::1 è invece riservato agli esempi.</i>
</details>

### ✅ Link-local fe80::/10: solo sul cavo

Un indirizzo **link-local** vale solo sullo stesso collegamento: per esempio i dispositivi della stessa LAN, anche attraverso switch o un punto di accesso Wi-Fi. **I router non inoltrano pacchetti con indirizzi link-local verso altri collegamenti**, nemmeno verso un'altra LAN della stessa azienda. Un'interfaccia IPv6 ne configura normalmente uno anche senza accesso a Internet. Il blocco è `fe80::/10`.

Questo indirizzo non lo digiti quasi mai a mano: i dispositivi lo usano **dietro le quinte** ancora prima di avere Internet funzionante.

**Che cosa ci fa davvero il tuo dispositivo:**
- **Chiedere «chi è il router?» (Gateway predefinito):** appena ti colleghi al Wi-Fi, il PC non ha ancora il suo indirizzo globale. Usa il suo `fe80::...` per parlare con il router di casa (che ha anche lui un `fe80::...`). Se controlli `ipconfig` sul PC, vedrai che il **Gateway predefinito** IPv6 è quasi sempre un indirizzo `fe80::...`!
- **Comunicare con un vicino:** due PC sullo stesso collegamento possono usare indirizzi link-local anche senza Internet, purché il servizio e i filtri lo permettano. Lo stesso valore può comparire su collegamenti diversi: nei comandi può quindi servire anche indicare l'interfaccia, per esempio il suffisso di zona visto in `fe80::1%12` su Windows.

🧪 `fe80::211:22ff:fe33:4455` è un esempio inventato. È come chiamare un compagno solo per nome: funziona finché siete nella stessa aula, ma fuori dall'aula non basta più.

⚠️ `fe80` non è un indirizzo «privato» come `192.168`: `192.168` può attraversare più router interni di un'azienda, mentre `fe80` non supera nemmeno il primo router.

<details>
<summary>🃏 <b>Dove vale un indirizzo link-local, e dove lo vedi spesso su un PC?</b></summary>
Vale solo nel collegamento locale (stesso cavo o Wi-Fi); su un PC compare spesso in <code>ipconfig</code> anche come indirizzo del Gateway predefinito.
</details>
<details>
<summary>🃏 <b>Quali indirizzi appartengono a fe80::/10?</b></summary>
Quelli che iniziano con un valore da fe80 a febf.
</details>

### 🔍 Multicast: un gruppo, non tutta Internet

**Multicast** significa inviare a un **gruppo di interfacce**, non a una singola destinazione. Il blocco è `ff00::/8`. IPv4 ha sia multicast sia **broadcast** (invio a tutti sul collegamento); <u>IPv6 non ha indirizzi broadcast e usa gruppi multicast per le funzioni che lo richiedono</u>.

**Che cosa ci fa davvero il tuo dispositivo:**
- **Parlare a tutti i nodi locali:** `ff02::1` identifica quel gruppo. Il `2` in `ff02` indica l'ambito del collegamento: il router non porta il messaggio su un'altra rete.
- **Cercare i router locali:** `ff02::2` identifica soltanto i router del collegamento. Il dispositivo può usarlo per chiedere informazioni di configurazione; i dettagli si vedranno più avanti.

<img src="Allegati/s1-ipv6-ambiti.svg" width="740" alt="Due reti locali separate da un router: fe80 e ff02 restano nella prima LAN; un indirizzo globale può raggiungere l'altra rete solo se ci sono rotte e filtri permissivi.">

*Non basta leggere «IPv6»: tipo e ambito dicono quali comunicazioni sono possibili. Un gruppo locale non diventa globale perché il router ha Internet.*

<details>
<summary>🃏 <b>Che cos'è ff02::1, e che differenza c'è con ff02::2?</b></summary>
<code>ff02::1</code> è il gruppo multicast di tutti i dispositivi del collegamento locale; <code>ff02::2</code> raggiunge invece solo i router di quel collegamento.
</details>
<details>
<summary>🃏 <b>Che cosa usa IPv6 al posto del broadcast?</b></summary>
Il multicast (blocco <code>ff00::/8</code>), che permette di parlare solo al gruppo interessato.
</details>

🧠 **Riferimento reale:** nelle proprietà di rete del tuo dispositivo puoi trovare un link-local anche quando manca l'accesso a Internet. È coerente: quel valore serve al collegamento locale, non dimostra che il provider offra connettività IPv6.

### 🤓 Loopback e unique local

`::1` è il **loopback**: il dispositivo parla con se stesso, esattamente come `127.0.0.1` in IPv4 (utile per provare un programma di rete sul proprio PC anche senza Wi-Fi).

Gli **unique local** appartengono a `fc00::/7`; quelli assegnati localmente iniziano con `fd` (`fd00::/8`). Sono destinati all'uso interno e possono attraversare router interni, ma non sono destinati all'instradamento sulla rete Internet pubblica.

Esiste infine l'**anycast**: più interfacce in luoghi diversi condividono un indirizzo; il routing sceglie quale raggiungere secondo i propri percorsi, non necessariamente secondo la distanza geografica.

<details>
<summary>🃏 <b>🤓 Che cosa indica ::1?</b></summary>
Il loopback: l'indirizzo con cui il dispositivo parla con se stesso, come 127.0.0.1 in IPv4.
</details>
<details>
<summary>🃏 <b>🤓 Un unique local resta sullo stesso collegamento come un link-local?</b></summary>
No: è destinato all'uso interno e può attraversare router interni; un link-local non viene inoltrato su altri collegamenti.
</details>
<details>
<summary>🃏 <b>🤓 Anycast sceglie il server geograficamente più vicino?</b></summary>
Non necessariamente: raggiunge una delle interfacce con quell'indirizzo secondo le scelte del routing, non secondo i chilometri.
</details>

✏️ **Esercizio (2 min).** Per `2001:db8::1`, `fe80::1` e `ff02::1` scrivi il tipo: globale, link-local o multicast. Poi dì quale dei tre un router non inoltra su Internet.

<details>
<summary>🃏 <b>Soluzione</b></summary>
<code>2001:db8::1</code> è un esempio con forma globale unicast, ma è riservato alla documentazione e non va usato su Internet; <code>fe80::1</code> è link-local; <code>ff02::1</code> è multicast di tutti i nodi del collegamento. Gli ultimi due non oltrepassano il collegamento. Nessuno dei tre è una destinazione pubblica operativa: il primo per la riserva agli esempi, gli altri per il loro ambito locale.
</details>

## 📚 Fonti e risorse

- [RFC 4291 - IPv6 Addressing Architecture](https://www.rfc-editor.org/rfc/rfc4291): la specifica dei tipi di indirizzo e del prefisso `/64`. Per consultazione.
- [RFC 5952 - Testo degli indirizzi IPv6](https://www.rfc-editor.org/rfc/rfc5952): le regole di scrittura e compressione con `::`. Si legge in pochi minuti.
- [RFC 8200 - IPv6](https://www.rfc-editor.org/rfc/rfc8200): la versione di IPv6 in uso oggi, in inglese.
- [RFC 3849 - Prefisso di documentazione 2001:db8::/32](https://www.rfc-editor.org/rfc/rfc3849): perché gli esempi usano `2001:db8`.
- [RFC 5737 - Indirizzi di documentazione IPv4](https://www.rfc-editor.org/rfc/rfc5737): perché l'esempio `203.0.113.7` è sicuro.
- [World IPv6 Launch](https://www.worldipv6launch.org/): il lancio del 6 giugno 2012, con gli aggiornamenti dei fornitori.
- [xkcd #865 - Nanobots](https://xkcd.com/865/): una vignetta classica (in inglese, un minuto di lettura) sull'idea di riuscire un giorno a esaurire perfino $2^{128}$ indirizzi.

**Immagini:** *IPv6 address structure-en.svg*, di Michel Bakni, licenza CC BY-SA 4.0 (Wikimedia Commons), modificata solo aggiungendo uno sfondo bianco (l'originale è trasparente e non si legge in tema scuro): <https://commons.wikimedia.org/wiki/File:IPv6_address_stracture-en.svg>. *xkcd #865 - Nanobots*, di Randall Munroe, licenza CC BY-NC 2.5, non modificata: <https://xkcd.com/865/>.

Gli schemi delle otto caselle e degli ambiti e l'interazione sono originali per questa dispensa. Il ticket usa dati inventati, non una schermata di un utente reale.

**Valori inventati:** tutti gli indirizzi degli esempi, tranne i prefissi e gli indirizzi standard `2000::/3`, `2001:db8::/32`, `fe80::/10`, `ff00::/8`, `ff02::1`, `ff02::2`, `ff02::fb`, `::1`, `fd00::/8` e `2001:4860:4860::8888`, che sono reali.

---

🏠 [Indice](../README.md) · [S2](./%28STU%29%204DI%20nov-dic%20S2%20-%20Router%20e%20tabelle%20di%20routing.md) ➡️

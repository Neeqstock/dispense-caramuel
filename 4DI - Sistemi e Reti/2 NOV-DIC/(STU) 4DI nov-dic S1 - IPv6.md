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

Non tutti questi 4,3 miliardi di valori si possono usare come indirizzi pubblici: una parte è riservata agli indirizzi privati e ad altri usi speciali.

**IANA** (*Internet Assigned Numbers Authority*) è l'ente che custodisce tutti gli indirizzi IPv4 e ne distribuisce i grandi blocchi agli enti regionali, che poi li passano ai fornitori di Internet. Funziona come un ufficio che distribuisce blocchi di numeri di telefono ai gestori: quando i blocchi finiscono, i gestori che arrivano dopo non ne ricevono altri. L'analogia vale per la distribuzione dei blocchi nuovi; non vale per i numeri già in uso, che continuano a funzionare.

Nel **2011 la riserva centrale di IANA si esaurisce**: IANA non ha più blocchi IPv4 da distribuire agli enti regionali. Gli indirizzi già assegnati continuano a funzionare. Cambia solo che chi ha bisogno di indirizzi nuovi non li trova più disponibili come prima.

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

**NAT** (*Network Address Translation*, traduzione degli indirizzi) è il meccanismo che permette a più dispositivi con indirizzi privati di usare lo stesso IPv4 pubblico. Nel caso domestico più comune lo fa il router di casa. Lo abbiamo già incontrato a settembre-ottobre.

🧪 Il telefono `192.168.1.25` chiede una pagina web. Il router sostituisce l'indirizzo di partenza del telefono con quello pubblico del router, per esempio `203.0.113.7` (valore inventato), e annota quale dispositivo ha fatto quale richiesta. Quando la risposta torna, il router guarda l'annotazione e la consegna al telefono giusto.

⚠️ Il NAT riduce il numero di indirizzi pubblici necessari, ma non crea nuovi indirizzi: lo spazio IPv4 resta di 4,3 miliardi. Inoltre il router ricorda solo le comunicazioni iniziate dai dispositivi interni; per questo un collegamento iniziato da un computer esterno verso un dispositivo interno è più difficile da realizzare. IPv6 affronta la scarsità in un altro modo: usa indirizzi con più bit. IPv4 e IPv6 convivono: perché una comunicazione usi IPv6, la rete e il programma devono supportarlo entrambi.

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

Il 6 giugno 2012 avviene il *World IPv6 Launch*: grandi fornitori attivano IPv6 in modo permanente. Per anni in rete circolava la battuta «IPv6 arriverà l'anno prossimo», perché l'adozione era lenta. Oggi IPv6 c'è davvero, ma non ha sostituito IPv4: le due versioni vengono usate insieme.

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

Un indirizzo IPv6 è lungo **128 bit**. Gli indirizzi possibili sono quindi 2^128: un numero con 39 cifre, circa 3,4 × 10^38.

Scrivere 128 cifre binarie sarebbe impraticabile. Per questo l'indirizzo si divide in **otto gruppi** di 16 bit, separati da due punti. Ogni gruppo si scrive in **esadecimale**, un sistema di numerazione con 16 cifre: da 0 a 9, poi da a a f (dove `a` vale 10 e `f` vale 15). Una cifra esadecimale rappresenta 4 bit: per esempio `f` vale 15, cioè `1111` in binario.

🧪 `2001:0db8:0000:0000:0000:0000:0000:0001` contiene otto gruppi separati da due punti. Ogni gruppo ha quattro cifre esadecimali.

⚙️ Quattro cifre esadecimali sono 4 × 4 = 16 bit, cioè un gruppo. Otto gruppi sono 8 × 16 = 128 bit, cioè l'indirizzo intero.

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

Otto gruppi sono lunghi da scrivere. Due regole permettono di accorciare l'indirizzo senza cambiarne il valore:

1. Si tolgono gli zeri iniziali di ogni gruppo: `0db8` diventa `db8` e `0000` diventa `0`.
2. Una sequenza di gruppi tutti a zero, uno dopo l'altro, si sostituisce con `::`.

Se ci sono più sequenze di gruppi a zero, la forma raccomandata comprime la più lunga; se hanno la stessa lunghezza, comprime la prima da sinistra. Un singolo gruppo `0` isolato si lascia scritto. Anche altre scritture possono rappresentare lo stesso indirizzo; queste regole servono a scriverlo sempre nello stesso modo.

⚠️ Si tolgono soltanto gli zeri **iniziali**: `0042` diventa `42`, ma `4020` resta `4020`. Cancellare uno zero in mezzo o in fondo cambierebbe il numero.

🧪 Partiamo da `2001:0db8:0000:0000:0000:0000:0000:0001`. Con la regola 1 otteniamo `2001:db8:0:0:0:0:0:1`. Con la regola 2 sostituiamo i cinque gruppi `0` consecutivi e otteniamo `2001:db8::1`.

Per ritrovare quanti zeri nasconde `::` si conta: nell'indirizzo ci devono essere otto gruppi, ne restano scritti tre (`2001`, `db8`, `1`), quindi `::` sostituisce 8 − 3 = 5 gruppi a zero.

<img src="Allegati/s1-ipv6-otto-caselle.svg" width="740" alt="Un indirizzo in otto caselle: 2001, 0db8, cinque gruppi 0000, 0042. I cinque gruppi zero diventano un solo simbolo doppio due punti: 2001:db8::42.">

*Comprimere non elimina bit: il simbolo `::` sta al posto dei gruppi a zero. Quando si espande l'indirizzo, si devono sempre ottenere otto gruppi.*

<u>In un indirizzo IPv6 si può scrivere il simbolo `::` una sola volta.</u>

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

Immagina di trovare l'indirizzo `2001:db8::1::5`. Sono scritti quattro gruppi (`2001`, `db8`, `1`, `5`), quindi mancano quattro gruppi per arrivare a otto. Questi quattro gruppi a zero vanno divisi fra i due `::`. Il primo `::` potrebbe sostituirne 1 e il secondo 3; oppure 2 e 2; oppure 3 e 1. Chi legge non ha modo di sapere quale divisione è giusta, e ogni divisione darebbe un indirizzo diverso.

⚠️ Per questo il protocollo vieta un secondo `::`. L'indirizzo deve essere **univoco**: deve avere una sola lettura possibile.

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

Come in IPv4, il **prefisso** indica quanti bit iniziali dell'indirizzo identificano la rete; i bit restanti identificano il singolo dispositivo dentro quella rete. In IPv6 la rete locale tipica ha prefisso **/64**: i primi 64 bit identificano la rete e gli altri 64 bit identificano l'interfaccia (la scheda di rete del dispositivo).

🧪 `2001:db8:4f2a:17::/64` indica la rete i cui indirizzi iniziano con i quattro gruppi `2001:db8:4f2a:17`. L'indirizzo `2001:db8:4f2a:17:5c1e:9d3b:7a20:4e81` appartiene a quella rete, perché i suoi primi quattro gruppi sono uguali.

<img src="Allegati/IPv6-address-structure-en.svg" width="640" alt="Struttura generale di un indirizzo IPv6 unicast">

*Struttura generale di un indirizzo IPv6 unicast: prima il prefisso di rete, poi l'identificatore dell'interfaccia.*

Un operatore (ISP, cioè il fornitore di Internet) di solito assegna a un cliente un blocco più grande, per esempio un prefisso `/48` o `/56`. La rete di casa ne prende una parte con prefisso `/64`. Sono valori tipici, non regole fisse.

<details>
<summary>🃏 <b>Quanti bit ha il prefisso di una rete locale tipica?</b></summary>
64, cioè /64.
</details>
<details>
<summary>🃏 <b>Quali bit indicano la rete in 2001:db8:4f2a:17::/64?</b></summary>
I primi 64 bit, cioè i primi quattro gruppi: 2001, db8, 4f2a e 17.
</details>

### 🔍 Perché /64 per la rete locale

Con /64 restano 64 bit per identificare le interfacce, quindi in una rete locale c'è posto per un numero enorme di dispositivi. Inoltre un dispositivo può costruirsi da solo i suoi 64 bit finali e unirli al prefisso della rete, senza che qualcuno li assegni a mano. Questa è la prassi comune; non è un obbligo del protocollo.

⚠️ `/64` non vuol dire «64 host»: vuol dire che 64 bit sono di rete. Gli indirizzi disponibili in una rete /64 sono 2^64, circa 18 miliardi di miliardi.

<details>
<summary>🃏 <b>Quanti indirizzi ci sono in una rete /64?</b></summary>
2^64, circa 18 miliardi di miliardi.
</details>

### 🤓 Quanto spazio aggiunge IPv6

Passare da 32 a 128 bit non vuol dire avere quattro volte gli indirizzi. Ogni bit aggiunto raddoppia il numero di indirizzi possibili. Si aggiungono 96 bit (128 − 32), quindi lo spazio si moltiplica per **2^96**.

Nel blocco `2000::/3`, usato per le normali assegnazioni globali unicast, i primi 3 bit dell'indirizzo sono fissi e gli altri 125 possono variare. Con 3 bit esistono 2^3 = 8 combinazioni, e il blocco ne usa una: comprende quindi **un ottavo** dello spazio totale. Dentro il blocco, dei 64 bit di rete 3 sono già fissati: ne restano 61 liberi di variare, quindi ci stanno `2^61` reti `/64`. È una disponibilità enorme, ma non infinita: anche in IPv6 le assegnazioni vanno pianificate. Gli altri blocchi comprendono anche usi speciali: non sono tutti una riserva libera.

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

Un'interfaccia può avere più indirizzi IPv6 insieme, ciascuno con un compito diverso. Dalle prime cifre di un indirizzo si capisce di che tipo è. I tre tipi che vediamo servono a: comunicare oltre la rete locale (globale unicast), comunicare solo sul collegamento locale (link-local) e parlare a un gruppo di dispositivi (multicast). **Avere IPv6 non significa avere già un indirizzo globale o una connessione a Internet che funziona.**

### ✅ Globale unicast: l'indirizzo pubblico

**Unicast** significa che l'indirizzo identifica una sola interfaccia. Un indirizzo **globale unicast** serve a comunicare oltre il collegamento locale, anche su Internet. Le normali assegnazioni attuali stanno nel blocco `2000::/3`: gli indirizzi iniziano con `2` o con `3`. Dentro questo blocco ci sono anche eccezioni riservate, come quella dei nostri esempi.

**Che cosa fa davvero il tuo dispositivo con un indirizzo globale:**
- **Navigare:** se la rete e il servizio supportano IPv6, il dispositivo usa IPv6 per raggiungere il server; altrimenti può usare IPv4, se disponibile.
- **Ospitare un servizio:** un server può avere un proprio indirizzo globale, senza condividere quello del router tramite NAT. Però, perché i client lo raggiungano, devono esistere i percorsi (le rotte) che portano fino a lui, e il **firewall**, cioè il filtro del traffico, deve lasciare passare la comunicazione.

<u>Avere un indirizzo globale non basta per essere raggiungibili da Internet: serve anche una rotta fino al dispositivo, e il firewall deve permettere il traffico.</u> Indirizzamento, instradamento e filtri sono tre cose diverse.

🧪 `2001:db8::1` ha la forma di un indirizzo globale unicast, ma **non è un indirizzo pubblico operativo**: la RFC 3849 riserva `2001:db8::/32` alla documentazione. È una scelta degli standard tecnici, non una legge.

Un indirizzo globale è come un numero di telefono internazionale: è unico nel mondo, ma il numero da solo non porta la chiamata a destinazione; servono le centrali telefoniche, che per Internet sono i router. L'analogia non dice che un numero può essere bloccato da chi lo riceve: in IPv6 lo fa il firewall.

<details>
<summary>🃏 <b>Che cosa vuol dire globale unicast?</b></summary>
Un indirizzo per una singola interfaccia, destinato alla comunicazione globale; raggiungerlo richiede anche rotte e filtri adeguati. <i>2001:db8::1 è invece riservato agli esempi.</i>
</details>

### ✅ Link-local fe80::/10: solo sul cavo

Un indirizzo **link-local** vale solo sullo stesso collegamento: per esempio i dispositivi della stessa LAN, anche se sono collegati attraverso switch o un punto di accesso Wi-Fi. **I router non inoltrano i pacchetti con indirizzi link-local verso altri collegamenti**, nemmeno verso un'altra LAN della stessa azienda. Un'interfaccia IPv6 ne configura normalmente uno anche senza accesso a Internet. Il blocco è `fe80::/10`.

Questo indirizzo non lo scrivi quasi mai a mano: i dispositivi lo usano **dietro le quinte**, prima ancora di avere un collegamento a Internet funzionante.

**Che cosa fa davvero il tuo dispositivo con un link-local:**
- **Trovare il router:** appena ti colleghi al Wi-Fi, il PC non ha ancora un indirizzo globale. Usa il suo indirizzo `fe80::...` per parlare con il router di casa, che ha a sua volta un indirizzo `fe80::...`. Se esegui `ipconfig` sul PC, vedrai che il **Gateway predefinito** IPv6 (il router a cui il PC manda il traffico diretto fuori dalla rete locale) è quasi sempre un indirizzo `fe80::...`.
- **Comunicare con un vicino:** due PC sullo stesso collegamento possono scambiarsi dati con indirizzi link-local anche senza Internet, purché il servizio e i filtri lo permettano. Lo stesso indirizzo link-local può comparire su collegamenti diversi, perché vale solo dentro ciascuno. Per questo, in alcuni comandi, bisogna indicare anche quale interfaccia usare: su Windows si scrive un suffisso dopo il simbolo `%`, come in `fe80::1%12`, dove `12` è il numero dell'interfaccia.

🧪 `fe80::211:22ff:fe33:4455` è un esempio inventato. Funziona come chiamare un compagno solo per nome: se siete nella stessa aula, il nome basta; fuori dall'aula non basta più, perché nessuno sa a quale compagno ti riferisci.

⚠️ `fe80` non è un indirizzo «privato» come `192.168`. Un indirizzo `192.168` può passare attraverso più router interni di un'azienda. Un indirizzo `fe80` non passa nemmeno oltre il primo router.

<details>
<summary>🃏 <b>Dove vale un indirizzo link-local, e dove lo vedi spesso su un PC?</b></summary>
Vale solo nel collegamento locale (stesso cavo o Wi-Fi); su un PC compare spesso in <code>ipconfig</code> anche come indirizzo del Gateway predefinito.
</details>
<details>
<summary>🃏 <b>Quali indirizzi appartengono a fe80::/10?</b></summary>
Quelli che iniziano con un valore da fe80 a febf.
</details>

### 🔍 Multicast: un gruppo, non tutta Internet

**Multicast** significa inviare un messaggio a un **gruppo di interfacce**, non a una sola destinazione. Il blocco è `ff00::/8`. IPv4 ha sia il multicast sia il **broadcast**, cioè l'invio a tutti i dispositivi del collegamento. <u>IPv6 non ha indirizzi broadcast: quando serve parlare a più dispositivi, usa gruppi multicast.</u>

**Che cosa fa davvero il tuo dispositivo con il multicast:**
- **Parlare a tutti i dispositivi locali:** `ff02::1` è il gruppo che contiene tutti i dispositivi del collegamento. Il `2` in `ff02` indica l'ambito «collegamento locale»: il router non porta il messaggio su un'altra rete.
- **Cercare i router locali:** `ff02::2` è il gruppo che contiene soltanto i router del collegamento. Il dispositivo lo usa per chiedere ai router le informazioni di configurazione; i dettagli si vedranno più avanti.

<img src="Allegati/s1-ipv6-ambiti.svg" width="740" alt="Due reti locali separate da un router: fe80 e ff02 restano nella prima LAN; un indirizzo globale può raggiungere l'altra rete solo se ci sono rotte e filtri permissivi.">

*Non basta leggere «IPv6»: il tipo e l'ambito di un indirizzo dicono quali comunicazioni sono possibili. Un gruppo multicast locale non diventa globale solo perché il router è collegato a Internet.*

<details>
<summary>🃏 <b>Che cos'è ff02::1, e che differenza c'è con ff02::2?</b></summary>
<code>ff02::1</code> è il gruppo multicast di tutti i dispositivi del collegamento locale; <code>ff02::2</code> raggiunge invece solo i router di quel collegamento.
</details>
<details>
<summary>🃏 <b>Che cosa usa IPv6 al posto del broadcast?</b></summary>
Il multicast (blocco <code>ff00::/8</code>), che permette di parlare solo al gruppo interessato.
</details>

🧠 **Riferimento reale:** nelle proprietà di rete del tuo dispositivo puoi trovare un indirizzo link-local anche quando manca l'accesso a Internet. È normale: quell'indirizzo serve solo per il collegamento locale e non dimostra che il provider offra IPv6.

### 🤓 Loopback e unique local

`::1` è il **loopback**: il dispositivo parla con se stesso, proprio come `127.0.0.1` in IPv4. È utile per provare un programma di rete sul proprio PC anche senza Wi-Fi.

Gli **unique local** appartengono al blocco `fc00::/7`; quelli assegnati localmente iniziano con `fd` (`fd00::/8`). Sono pensati per l'uso interno di una rete: possono passare attraverso i router interni, ma non devono essere instradati su Internet.

Esiste infine l'**anycast**: lo stesso indirizzo è assegnato a più interfacce in luoghi diversi. Quando un dispositivo scrive a quell'indirizzo, il routing consegna il pacchetto a una sola di quelle interfacce, scelta in base ai percorsi della rete. Non è detto che sia la più vicina in chilometri.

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

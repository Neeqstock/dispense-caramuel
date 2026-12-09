⬅️ [S1 - Memorie di massa](./%28STU%29%203EI%20nov-dic%20S1%20-%20Memorie%20di%20massa.md) · 🏠 [Indice](../README.md) · [S3 - Virtualizzazione](./%28STU%29%203EI%20nov-dic%20S3%20-%20Virtualizzazione.md) ➡️

# 🚀 Dall'accensione al sistema operativo

**3EI · Novembre-Dicembre · S2 · Teoria · ⏱️ circa 45 minuti** (lettura e ✏️; i 🤓 sono facoltativi).

> **Legenda:** ✅ minimo da sapere · 🔍 dettagli per il voto massimo · 🤓 approfondimento facoltativo · 📜 storia · 🧪 esempio · 🧠 da ricordare · ✏️ da fare · ⚠️ errore comune · 🛠️ strumento · 🃏 flashcard: rispondi a voce, poi apri per controllare · 🚪 uscita · 🔁 ripasso

🔁 **Ripasso:** [ciclo macchina (ottobre S4)](../1%20SETT-OTT/%28STU%29%203EI%20sett-ott%20S4%20-%20Il%20ciclo%20macchina.md) e [partizioni e memorie persistenti (S1)](./%28STU%29%203EI%20nov-dic%20S1%20-%20Memorie%20di%20massa.md).

🎮 **Attività interattiva:** [Il portatile di Giacomo](./Operazione%20Boot.html) · circa 60 minuti, compreso il confronto. Fai partire un portatile con schermate quasi vere (POST, setup UEFI, installer, GRUB) e affronta trappole reali: BitLocker, Avvio rapido, un aggiornamento che fa sparire il menu. Non modifica il tuo computer. Se non si apre da qui, usa la [versione online](https://neeqstock.github.io/dispense-caramuel/3EI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Operazione%20Boot.html).

<img src="Allegati/3ei-nov-dic-s2-dall-accensione-al-sistema-operativo-mappa-html-1.svg" alt="Mappa mentale: Dall'accensione al sistema operativo" width="100%">

<a id="il-problema-delluovo-e-della-gallina"></a>
## 📜 Il firmware risolve il paradosso dell'accensione senza sistema operativo in RAM

Ogni mattina premi il pulsante di accensione del tuo PC e, dopo qualche secondo, compare la schermata di blocco. Eppure, un attimo prima di premere quel pulsante, la RAM era completamente vuota e nessun programma stava girando. Come fa una macchina che parte da zero a caricare un sistema operativo grande decine di gigabyte? È il problema dell'uovo e della gallina: per far partire un programma dal disco serve un altro programma che sappia leggere il disco.

📜 Nei primi computer degli anni Cinquanta, come l'**IBM 701** (1952), la soluzione era umana: l'operatore girava una manopola per scegliere da dove leggere (schede perforate o nastro) e premeva *Load*, facendo entrare la prima istruzione a mano. Poi arrivò l'idea delle memorie non volatili saldate sulla scheda madre, e negli anni Ottanta il PC IBM rese standard il **BIOS**. Oggi quasi tutti i PC usano il suo successore moderno, la **UEFI**.

E questo è esattamente il momento in cui il nostro filo rosso entra nel vivo: <u>se vuoi installare Linux sul tuo PC accanto a Windows, devi capire chi parte per primo e come il disco è diviso in partizioni.</u>

---

<a id="chi-parte-per-primo"></a>
## Il firmware avvia il computer prima del sistema operativo

<a id="ram-vuota-e-sistema-sul-disco"></a>
### ✅ La RAM si svuota allo spegnimento e il sistema resta sul disco

Quando il PC è spento:

- La **RAM** (memoria di lavoro) è **vuota**, perché è volatile.
- Il **sistema operativo** (Windows, Linux o macOS) sta sul **disco** (SSD o HDD), che è persistente.

Appena dai corrente, la CPU non sa ancora che cosa sia un file, una cartella o un SSD: sa soltanto eseguire istruzioni da un indirizzo fisso. <u>All'accensione il sistema operativo non può partire da solo.</u>

🛠️ **Sul tuo dispositivo:** su Windows scrivi `msinfo32` nella ricerca di Start e premi Invio. Guarda le righe **Memoria fisica installata (RAM)** e **Modalità BIOS**: leggerai quasi certamente **UEFI** (sui PC più vecchi, *Legacy*). Solo lettura, non si modifica nulla.

<details>
<summary>🃏 <b>Perché il sistema operativo non parte subito dal disco all'accensione?</b></summary>
Perché la RAM è vuota e la CPU non sa ancora leggere i file sul disco senza un programma iniziale già pronto.
</details>

<a id="il-firmware-bios-e-uefi"></a>
### ✅ Il firmware BIOS o UEFI vive su un chip della scheda madre

La soluzione al problema dell'uovo e della gallina è il **firmware**: un piccolo programma già salvato in una **memoria non volatile** (flash/ROM) direttamente sulla **scheda madre**. Non si cancella quando spegni il PC.

Appena arriva corrente, la CPU punta subito a quella memoria ed esegue il firmware.

- **BIOS** (*Basic Input/Output System*): il firmware storico dei PC (nato negli anni Ottanta).
- **UEFI** (*Unified Extensible Firmware Interface*): il firmware moderno presente sui PC attuali, più veloce, con interfaccia grafica e supporto a dischi enormi.

<img src="Allegati/nov-dic-s4-chip-bios-su-scheda-madre.jpg" width="480" alt="Chip BIOS su una vecchia scheda madre AT">

*Un chip del firmware su una scheda madre: il programma di partenza vive qui dentro, non sul disco.*

<details>
<summary>🃏 <b>Dove si trova il firmware e perché non sparisce allo spegnimento?</b></summary>
Sta in una memoria non volatile sulla scheda madre, quindi conserva i dati anche senza corrente.
</details>
<details>
<summary>🃏 <b>Che differenza c'è fra BIOS e UEFI?</b></summary>
Svolgono lo stesso compito di avvio, ma BIOS è il sistema storico e UEFI è lo standard moderno, capace di leggere partizioni e dischi oltre 2 TB.
</details>

---

<a id="la-sequenza-di-avvio"></a>
## La sequenza di avvio porta il controllo dal firmware al kernel

<a id="sei-tappe-in-ordine"></a>
### ✅ Sei tappe portano il PC dall'accensione al desktop

<img src="Allegati/s2-sequenza-boot.svg" alt="Schema della sequenza di avvio in sei tappe: accensione, firmware, POST, ordine di avvio, bootloader e kernel" width="100%">
*Schema originale per questa dispensa: la staffetta dall'accensione al sistema operativo, dal chip sulla scheda madre alla RAM.*

🎮 **Metti alla prova la sequenza:**
- [Operazione Boot — Il portatile di Giacomo](Operazione%20Boot.html) ([versione online](https://neeqstock.github.io/dispense-caramuel/3EI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Operazione%20Boot.html)) — simulazione completa dell'installazione Linux con POST, UEFI, BitLocker e GRUB.
- [Simulatore della sequenza di boot](Allegati/s2-simulatore-ordine-boot.html) ([versione online](https://neeqstock.github.io/dispense-caramuel/3EI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s2-simulatore-ordine-boot.html)) — avanza tappa per tappa tra chip, disco e RAM e prova guasti reali (RAM assente, pila CR2032 scarica, partizione EFI mancante).

Il **boot** (abbreviazione di *bootstrap*) è una **staffetta**: ogni programma prepara il terreno a un programma più grande e gli passa il testimone. *Limite della metafora:* in una staffetta i corridori sono alla pari; nel boot ogni corridore sa fare molte più cose del precedente.

| Tappa | Chi lavora | Che cosa succede | Dove sta il programma |
|---|---|---|---|
| 1. **Accensione** | Alimentatore e hardware | Arriva corrente e la CPU parte da un indirizzo fisso. | — |
| 2. **Firmware** | BIOS o UEFI | Prende il controllo del processore. | Chip sulla scheda madre |
| 3. **POST** | Firmware | Controlla che CPU, RAM e periferiche rispondano. | Chip sulla scheda madre |
| 4. **Bootloader** | Firmware → Bootloader | Il firmware cerca il disco di avvio e carica in RAM il bootloader. | Disco → copiato in RAM |
| 5. **Caricamento del SO** | Bootloader | Trova il sistema operativo e lo copia in RAM. | Disco → copiato in RAM |
| 6. **Sistema operativo** | Kernel e servizi | Il **kernel** (nucleo del SO) prende il controllo e avvia rete, grafica e schermata di accesso. | RAM |

<details>
<summary>🃏 <b>Elenca in ordine le sei tappe dall'accensione al sistema operativo.</b></summary>
Accensione, firmware, POST, bootloader, caricamento del sistema operativo, sistema operativo in esecuzione.
</details>

<a id="post"></a>
### ✅ Il POST controlla che i componenti essenziali rispondano

**POST** (*Power-On Self-Test*, auto-test all'accensione) è il controllo rapido che il firmware fa sui componenti essenziali. Se un banco di RAM è staccato o guasto, il POST si ferma e il PC avvisa con dei bip o una spia lampeggiante, perché senza RAM funzionante non c'è dove caricare il sistema.

<a id="bootloader-e-kernel"></a>
### ✅ Il bootloader carica il kernel del sistema operativo in RAM

Il firmware non conosce i dettagli di Windows o Linux. Il **bootloader** è il ponte: un piccolo programma che sa leggere il disco, mostrare un menu se ci sono più sistemi (per esempio **GRUB** su Linux) e caricare in RAM il **kernel**, cioè il nucleo del sistema operativo.

✏️ **Riordina senza guardare.** Metti in ordine: *kernel in esecuzione, POST, accensione, bootloader, firmware*. Per ciascuno, scrivi se il programma sta sul chip, sul disco o in RAM.

<details>
<summary>🃏 <b>Soluzione</b></summary>
Ordine: 1) <b>accensione</b> (alimentazione); 2) <b>firmware</b> (sul chip della scheda madre); 3) <b>POST</b> (eseguito dal firmware sul chip); 4) <b>bootloader</b> (letto dal disco nella partizione EFI e caricato in RAM); 5) <b>kernel in esecuzione</b> (caricato in RAM dal disco).
</details>

<details>
<summary>🃏 <b>Che cos'è il POST?</b></summary>
Il controllo iniziale che il firmware esegue all'accensione per verificare che CPU, RAM e periferiche rispondano.
</details>
<details>
<summary>🃏 <b>Che cos'è il bootloader?</b></summary>
Il piccolo programma caricato dal firmware che trova il sistema operativo sul disco e ne carica il kernel in RAM.
</details>

<a id="impostazioni-e-firmware"></a>
### 🔍 Il firmware legge le impostazioni da una memoria dedicata sulla scheda madre

Il firmware è un **programma** conservato in un chip di memoria non volatile: resta lì anche senza alimentazione. Nei PC più vecchi, alcune impostazioni erano invece conservate in una piccola memoria CMOS che aveva bisogno della batteria per mantenerle. La batteria alimenta anche l'orologio quando il computer è spento.

Se la batteria si scarica, l'orologio può perdere l'ora e, nei sistemi che usano memoria volatile per le impostazioni, queste possono tornare ai valori predefiniti. Nei PC moderni molte impostazioni UEFI sono salvate in memoria non volatile e possono rimanere anche senza batteria: dipende dalla scheda madre.

---

## La mappa del disco: MBR e GPT

Per trovare il bootloader, il firmware deve sapere come è diviso il disco. In S1 abbiamo visto che un disco si divide in **partizioni**. All'inizio del disco c'è sempre una **tabella delle partizioni**: la mappa che dice dove inizia e dove finisce ogni partizione. Esistono due formati storici di questa mappa.

### ✅ MBR e il limite dei 2 TB

**MBR** (*Master Boot Record*) è lo schema nato negli anni Ottanta per i PC con BIOS. Sta tutto nei primi **512 byte** del disco (il primo settore) e contiene un piccolo codice di avvio più una tabella che descrive le partizioni.

L'MBR ha due limiti rigidi:

1. Può descrivere al massimo **4 partizioni primarie** (per averne di più bisognava trasformarne una in *partizione estesa* e metterci dentro delle *partizioni logiche*).
2. Usa numeri a 32 bit per contare i settori. Se i settori sono da 512 byte: 2<sup>32</sup> × 512 byte ≈ 2,2 TB. <u>In questo caso, oltre i <strong>2 TB</strong>, l'MBR non riesce più a indirizzare lo spazio del disco.</u>

<img src="Allegati/s2-gparted-dual-boot-wikimedia.png" alt="Schermata reale di GParted con partizioni Windows NTFS e partizioni Linux nella partizione estesa" width="835">
*Schermata reale storica di GParted: le partizioni NTFS sono di Windows; la partizione estesa `sda3` contiene quelle logiche di Linux. È un esempio diverso dal disco GPT con EFI descritto sotto.*

<details>
<summary>🃏 <b>Quali sono i due limiti principali dello schema MBR?</b></summary>
Al massimo 4 partizioni primarie e un limite di capacità di circa 2 TB per il disco.
</details>

<a id="gpt"></a>
### ✅ Lo schema GPT supera il limite dei 2 TB e conserva una copia di sicurezza

**GPT** (*GUID Partition Table*) è lo schema moderno progettato insieme alla **UEFI**. Supera i limiti dell'MBR:

- Supporta dischi enormi (ben oltre i 2 TB, fino a miliardi di terabyte) e fino a 128 partizioni standard senza trucchi.
- Tiene una **copia di sicurezza** della tabella alla fine del disco e usa un controllo di integrità (CRC): se l'inizio del disco si corrompe, il sistema può recuperare la mappa.

🎮 **Visualizzazione interattiva:** [Simulatore MBR vs GPT e Dual Boot](Allegati/s2-simulatore-partizioni-mbr-gpt.html) ([versione online](https://neeqstock.github.io/dispense-caramuel/3EI%20-%20Sistemi%20e%20Reti/2%20NOV-DIC/Allegati/s2-simulatore-partizioni-mbr-gpt.html)) — confronta un SSD da 512 GB e uno da 4 TB in MBR e GPT, poi simula la riduzione di Windows `C:` e l'aggiunta di Linux.

✏️ **Prevedi e spiega.** Compri un SSD nuovo da 4 TB per il tuo PC fisso. Puoi formattarlo con schema MBR se vuoi usarlo tutto? Perché?

<details>
<summary>🃏 <b>Soluzione</b></summary>
No: lo schema MBR indirizza al massimo circa <b>2 TB</b> (con settori da 512 byte). Su un disco da 4 TB, gli altri 2 TB resterebbero inutilizzabili: serve lo schema <b>GPT</b>.
</details>

<details>
<summary>🃏 <b>Perché oggi si usa GPT invece di MBR?</b></summary>
Perché GPT supera il limite dei 2 TB e delle 4 partizioni dell'MBR, e conserva una copia di sicurezza della tabella delle partizioni.
</details>

<a id="partizioni-di-avvio"></a>
### ✅ La partizione EFI ospita i bootloader accanto alle partizioni di sistema

<img src="Allegati/s2-gpt-efi-dualboot.svg" alt="Schema disco GPT in dual boot: partizione EFI condivisa da Windows Boot Manager e GRUB, partizione Windows NTFS e partizione Linux ext4" width="100%">
*Schema originale per questa dispensa: in un disco GPT con dual boot, Windows e Linux condividono la stessa partizione EFI ma occupano partizioni dati separate.*

Se apri lo strumento di gestione dei dischi sul tuo PC Windows, non vedrai una sola partizione `C:`, ma diverse partizioni piccole attorno a essa. Ognuna ha un ruolo preciso:

| Partizione | Dimensione tipica | A che cosa serve |
|---|---|---|
| **Partizione EFI (ESP)** | 100–500 MB (FAT32) | È la «stanza d'ingresso» della UEFI: contiene i file dei **bootloader** (sia di Windows sia di un eventuale Linux). |
| **Partizione di sistema (Windows)** | Quasi tutto il disco (NTFS) | Contiene Windows, i programmi e i tuoi file (`C:`). |
| **Partizione di ripristino** | 500 MB – qualche GB | Contiene gli strumenti di emergenza (*Windows RE*) per riparare il PC se Windows non parte più. |

*(Sui PC Windows con GPT c'è spesso anche una minuscola partizione riservata MSR da 16 MB usata internamente dal sistema.)*

🛠️ **Sul tuo dispositivo:** su Windows clicca con il tasto destro sul pulsante Start → **Gestione disco**. Vedrai esattamente queste partizioni in sola lettura: osserva dove sta la partizione di sistema EFI e quanto è piccola rispetto a `C:`.

<details>
<summary>🃏 <b>Che cosa contiene la partizione EFI (ESP)?</b></summary>
Contiene i bootloader dei sistemi operativi installati, così la UEFI sa che cosa avviare.
</details>
<details>
<summary>🃏 <b>A che cosa serve la partizione di ripristino?</b></summary>
Contiene gli strumenti di emergenza per avviare e riparare il sistema operativo quando non riesce più a partire normalmente.
</details>

---

<a id="setup-uefi-e-ordine-di-avvio"></a>
## Il setup UEFI decide l'ordine di avvio e la sicurezza

<a id="ordine-di-avvio"></a>
### ✅ L'ordine di avvio indica alla UEFI su quale disco cercare il bootloader

Di solito il PC cerca il bootloader sull'SSD interno e avvia Windows. Ma se vuoi installare Linux (o avviare uno strumento di emergenza), devi far partire il PC da una **chiavetta USB**.

Nel menu di configurazione della UEFI c'è l'**ordine di avvio** (*boot order*): una lista di dispositivi provati in sequenza (per esempio: *1. Chiavetta USB, 2. SSD interno*).

**Come si entra nel setup UEFI:** subito dopo aver premuto il tasto di accensione, prima che compaia Windows, si preme un tasto specifico che dipende dal produttore del PC (i più comuni sono **F2**, **Canc / DEL**, **F10**, **F12** o **Esc**, spesso indicati per un secondo sullo schermo iniziale). Oggi Windows permette anche di entrarci riavviando dalle impostazioni di ripristino (*Avvio avanzato*).

<img src="Allegati/s2-screen-msinfo32-uefi.svg" alt="Confronto tra la finestra Informazioni di sistema (msinfo32) e la schermata Boot Order nel setup UEFI" width="100%">
*Ricostruzione illustrativa, non uno screenshot reale: a sinistra `msinfo32` su Windows, a destra un possibile ordine di avvio UEFI.*

✏️ **Prova sul telefono (solo lettura): entra nel bootloader Android.** Anche lo smartphone ha un bootloader prima di Android. Se hai un telefono Android (oppure osserva con un compagno), prova a entrarci **senza modificare nulla**:
1. Spegni del tutto il telefono.
2. Accendilo tenendo premuti insieme **Accensione + Volume Giù** (su alcuni modelli cambia la combinazione, per esempio **Volume Su** oppure su Samsung i due tasti volume collegando il cavo USB al PC).
3. Quando compare la schermata nera del bootloader (*Fastboot / Bootloader mode*), **non selezionare** voci di cancellazione o sblocco (*Wipe*, *Factory reset*, *Unlock*). Leggi due informazioni sullo schermo (per esempio il nome del modello o lo stato `Device state: locked`), poi scegli **Start** / **Reboot** con i tasti volume e conferma con **Accensione** (oppure tieni premuto Accensione per circa 10–15 secondi) per tornare normalmente ad Android.

<details>
<summary>🃏 <b>Soluzione</b></summary>
La schermata iniziale che vedi è proprio il <b>bootloader</b> del telefono (spesso in modalità <i>Fastboot</i>), equivalente per ruolo a quello che abbiamo visto sul PC: si avvia prima del sistema operativo e mostra se il bootloader è bloccato (<code>locked</code>, impostazione normale di sicurezza) e quale voce serve per avviare Android (<code>Start</code>) o entrare in <i>Recovery</i>. Uscendo con <code>Start</code>/<code>Reboot</code> non modifichi alcun dato.
</details>

<details>
<summary>🃏 <b>A che cosa serve cambiare l'ordine di avvio nella UEFI?</b></summary>
Serve a dire al firmware di provare prima un altro dispositivo (per esempio una chiavetta USB) invece del disco interno.
</details>

<a id="secure-boot-e-csm"></a>
### 🔍 Secure Boot controlla la firma del bootloader, CSM simula il vecchio BIOS

Dentro il setup UEFI compaiono spesso due opzioni importanti quando si parla di altri sistemi operativi:

- **Secure Boot:** un controllo di sicurezza che fa partire solo bootloader con una **firma digitale** riconosciuta, per bloccare virus che provano a nascondersi prima del sistema operativo. Le distribuzioni Linux più diffuse (come Ubuntu) hanno firme riconosciute e funzionano anche con Secure Boot attivo.
- **CSM (*Compatibility Support Module* / Legacy):** una modalità di compatibilità che fa comportare la UEFI come un vecchio BIOS (per avviare dischi MBR molto vecchi). Sui PC recenti si tiene quasi sempre disattivata.

<a id="avvio-rapido-di-windows"></a>
### 🤓 L'avvio rapido di Windows lascia il disco bloccato per Linux

Quando clicchi *Arresta il sistema* su Windows, spesso il PC non si spegne del tutto: con l'**Avvio rapido** (*Fast Startup*) salva su disco lo stato del kernel per ripartire prima. Questo crea un problema pratico se usi due sistemi sullo stesso PC: Windows lascia il disco «bloccato» a metà, quindi Linux non può scrivere sulla partizione di Windows senza rischiare errori. Il comando **Riavvia**, invece, fa una chiusura completa.

---

<a id="installare-linux-accanto-a-windows"></a>
## Installare Linux accanto a Windows richiede una live USB e GRUB

Eccoci al cuore del nostro filo rosso: *come si mette Linux su un PC che ha già Windows?*

<a id="live-usb"></a>
### ✅ La live USB esegue Linux in RAM senza modificare il disco interno

Prima di modificare il disco fisso, quasi tutte le distribuzioni Linux permettono di avviare una **live USB**: una chiavetta USB avviabile che contiene un intero sistema Linux funzionante.

Scegliendo la chiavetta dall'ordine di avvio della UEFI, il sistema operativo parte **direttamente dalla chiavetta e lavora in RAM**, senza scrivere una sola riga sull'SSD interno. Serve per:

1. Provare se Wi-Fi, audio e schermo funzionano sul tuo PC.
2. Usare strumenti di recupero se Windows è bloccato.
3. Avviare il programma di installazione vero e proprio.

<details>
<summary>🃏 <b>Che cos'è una live USB e perché conviene usarla prima di installare Linux?</b></summary>
È una chiavetta avviabile che fa girare Linux in RAM senza toccare il disco interno, permettendo di provare la compatibilità prima di installare.
</details>

<a id="dual-boot-e-grub"></a>
### ✅ Il dual boot usa la stessa partizione EFI e sceglie il sistema con GRUB

Avere due sistemi operativi sullo stesso disco si chiama **dual boot**. Installare Linux accanto a Windows richiede **tre decisioni** precise (nessuna va fatta a caso):

1. **Liberare spazio sul disco:** si riduce la partizione di Windows (`C:`) per creare spazio non allocato dove mettere le nuove partizioni di Linux (di solito con file system **ext4**).
2. **Condividere la partizione EFI:** non serve creare una seconda partizione EFI; l'installer di Linux aggiunge il proprio bootloader dentro la **stessa partizione EFI** già usata da Windows.
3. **Scegliere il sistema all'accensione con GRUB:** Linux installa **GRUB** (*Grand Unified Bootloader*). Da quel momento, quando accendi il PC, la UEFI avvia GRUB, che ti mostra un menu per scegliere se far partire Linux oppure Windows.

<img src="Allegati/s2-grub-ubuntu-windows-wikimedia.png" alt="Schermata reale di GRUB con voci per Ubuntu 8.04 e Windows Vista" width="772">
*Schermata reale storica di GRUB: il menu offre Ubuntu 8.04 e Windows Vista. Le voci e l'aspetto cambiano da un PC all'altro.*

Per vedere anche schermate reali di un installer più recente, guarda la [guida ufficiale di Ubuntu](https://ubuntu.com/tutorials/install-ubuntu-desktop#6-type-of-installation): mostra le scelte di installazione e lo spazio sul disco. Le opzioni disponibili dipendono dal computer; prima di modificare le partizioni serve un backup.

✏️ **Metti in ordine le tre decisioni.** Un tuo compagno vuole installare Linux accanto a Windows. Scrivi in tre frasi semplici che cosa succede allo spazio sul disco, alla partizione EFI e alla schermata di accensione.

<details>
<summary>🃏 <b>Soluzione</b></summary>
1) <b>Spazio sul disco:</b> si riduce la partizione di Windows (<code>C:</code>) per ricavare spazio libero dove creare la partizione Linux (di solito <code>ext4</code>). 2) <b>Partizione EFI:</b> non se ne crea una nuova, ma Linux aggiunge il file di GRUB dentro la stessa partizione EFI già usata da Windows. 3) <b>Schermata di accensione:</b> all'avvio la UEFI lancia GRUB, che mostra il menu per scegliere Linux o Windows.
</details>

<details>
<summary>🃏 <b>Che cos'è il dual boot e quale ruolo ha GRUB?</b></summary>
Il dual boot è la presenza di due sistemi operativi sullo stesso disco; GRUB è il bootloader che mostra il menu all'accensione per scegliere quale avviare.
</details>

<a id="rischi-e-alternative"></a>
### 🔍 Il dual boot richiede backup per evitare perdite di dati sul disco

Il dual boot fa girare Linux **direttamente sull'hardware**, a piena velocità, ma ha due rischi reali:

- **Errore di partizionamento:** scegliere la partizione sbagliata durante l'installazione cancella Windows e tutti i dati personali. **Regola d'oro: fare sempre un backup su un disco esterno prima di toccare le partizioni.**
- **Aggiornamenti:** a volte un grande aggiornamento di Windows riscrive l'ordine di avvio nella UEFI facendo sparire il menu di GRUB (Linux è ancora sul disco, ma bisogna rimettere GRUB in cima all'ordine di avvio).

Se vuoi solo provare Linux o programmarci sopra senza alcun rischio per il disco, esistono alternative molto più sicure: una **macchina virtuale** (che vedremo in S3) oppure **WSL** (*Windows Subsystem for Linux*, su Windows).

> 🧠 <u>Tutto ha un compromesso:</u> la catena del boot garantisce che la macchina parta sempre da una base sicura (firmware) e possa caricare sistemi diversi (bootloader). Il dual boot ti dà tutta la potenza dell'hardware per due sistemi, ma al prezzo di toccare le partizioni e rischiare i dati.

---

## 🚪 Uscita

1. Che cosa succede se un disco da 3 TB viene inizializzato con MBR invece che con GPT?
2. Quali sono i tre elementi che uniscono Windows e Linux quando sono installati in dual boot sullo stesso PC UEFI?

---

## 📚 Fonti e risorse

- [Unified Extensible Firmware Interface — Wikipedia IT](https://it.wikipedia.org/wiki/Unified_Extensible_Firmware_Interface) e [BIOS — Wikipedia IT](https://it.wikipedia.org/wiki/BIOS): differenze tra BIOS e UEFI.
- [Master Boot Record — Wikipedia IT](https://it.wikipedia.org/wiki/Master_Boot_Record) e [GUID Partition Table — Wikipedia IT](https://it.wikipedia.org/wiki/GUID_Partition_Table): limiti dell'MBR (4 partizioni, 2 TB) e vantaggi di GPT.
- [Partizione (informatica) — Wikipedia IT](https://it.wikipedia.org/wiki/Partizione_(informatica)) e [EFI system partition — Wikipedia EN](https://en.wikipedia.org/wiki/EFI_system_partition): partizioni primarie, estese e ruolo dell'ESP.
- [UEFI/GPT-based hard drive partitions — Microsoft Learn](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/configure-uefigpt-based-hard-drive-partitions) e [Secure boot — Microsoft Learn](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/oem-secure-boot): layout ufficiale delle partizioni Windows e funzionamento di Secure Boot.
- [Live USB — Wikipedia IT](https://it.wikipedia.org/wiki/Live_USB) e [GRUB — Wikipedia IT](https://it.wikipedia.org/wiki/GRUB): live USB e bootloader multi-sistema.
- [Install Ubuntu Desktop — Ubuntu Tutorials](https://ubuntu.com/tutorials/install-ubuntu-desktop) (in inglese, con immagini): guida ufficiale passo-passo per capire cosa chiede un installer Linux reale.
- Schermata GParted: Mattias.Campe, *Screenshot of Gparted of a dual boot Windows-Ubuntu system*, Wikimedia Commons, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), [pagina del file](https://commons.wikimedia.org/wiki/File:Screenshot_of_Gparted_of_a_dual_boot_Windows-Ubuntu_system.png), senza modifiche.
- Schermata GRUB: Rivanfebrian123, *GRUB with ubuntu and windows vista*, Wikimedia Commons, [pubblico dominio secondo la pagina del file](https://commons.wikimedia.org/wiki/File:GRUB_with_ubuntu_and_windows_vista.png).
- Immagine chip BIOS: Zac Luzader (Codeczero), *AT Motherboard RTC and BIOS*, Wikimedia Commons, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [pagina del file](https://commons.wikimedia.org/wiki/File:AT_Motherboard_RTC_and_BIOS.jpg).

---

⬅️ [S1 - Memorie di massa](./%28STU%29%203EI%20nov-dic%20S1%20-%20Memorie%20di%20massa.md) · 🏠 [Indice](../README.md) · [S3 - Virtualizzazione](./%28STU%29%203EI%20nov-dic%20S3%20-%20Virtualizzazione.md) ➡️

⬅️ [S4 - Pipelining, parallelismo e set di istruzioni](./%28STU%29%203EI%20nov-dic%20S4%20-%20Pipelining%2C%20parallelismo%20e%20set%20di%20istruzioni.md) · 🏠 [Indice](../README.md)

# 🧩 Ripasso e collegamenti

**3EI · Novembre-Dicembre · S5 · Studio e ripasso · ⏱️ circa 60-75 minuti** (consigliato in due o tre sessioni brevi).

> **Legenda:** ✅ minimo da sapere · 🔍 dettagli per il voto massimo · 🤓 approfondimento facoltativo · 📜 storia · 🧪 esempio · 🧠 da ricordare · ✏️ da fare · ⚠️ errore comune · 🃏 flashcard: rispondi a voce, poi apri per controllare · 🚪 uscita · 🔁 ripasso

<img src="Allegati/3ei-nov-dic-s5-ripasso-e-collegamenti-mappa-html-1.svg" alt="Mappa mentale: Ripasso e collegamenti" width="100%">

<a id="il-filo-del-bimestre"></a>
## Il filo del bimestre collega memoria, avvio, VM e parallelismo

<a id="tre-domande-un-solo-percorso"></a>
### ✅ Tre domande pratiche collegano tutto il bimestre

Ottobre ha costruito la macchina di Von Neumann dentro la CPU. Novembre e dicembre hanno risposto a tre domande pratiche:

1. **Che cosa resta quando spegni il PC?** (S1) → La RAM si svuota, la memoria di massa no. HDD e SSD hanno limiti diversi su frammentazione, TRIM e usura.
2. **Chi parte per primo e chi ospita chi?** (S2–S3) → All'accensione parte il firmware dalla scheda madre, legge la mappa del disco (MBR o GPT) e lancia il bootloader. Lo stesso schema si ripete dentro una macchina virtuale, ma al sicuro in un file.
3. **Come fa una macchina più cose insieme?** (S4) → Con istruzioni regolari (RISC), fasi sovrapposte (pipelining), più core fisici e attenzione alle regole del linguaggio (il GIL in Python).

📜 Dalla prima tessera perforata del telaio di Jacquard al PC multi-core con due sistemi operativi, l'idea di fondo non è cambiata: **organizzare lavoro e memoria con compromessi chiari**.

<a id="tre-strade-per-mettere-linux-sul-pc"></a>
### ✅ Live USB, macchina virtuale e dual boot sono tre strade per usare Linux

| Strada | Come funziona | Rischio sui dati | Prestazioni | Unità |
|---|---|---|---|---|
| **Live USB** | Linux gira dalla chiavetta in RAM | Nessuno | Medie (dipende da USB) | S2 |
| **Macchina virtuale** | Linux gira in una finestra sopra Windows | Nessuno (è un file) | Ridotte (risorse divise) | S3 |
| **Dual boot** | Linux e Windows condividono disco ed EFI | Alto se sbagli partizione | Piene | S2 |

---

<a id="sintesi-rapida-delle-quattro-unità"></a>
## Sintesi rapida delle quattro unità del bimestre

<a id="s1-memorie-di-massa"></a>
### ✅ S1: Le memorie di massa conservano i dati con tecnologie e rischi diversi

<img src="Allegati/nov-dic-s6-gerarchia-memorie.png" width="560" alt="Gerarchia delle memorie: dai registri alla memoria di massa">

*Gerarchia delle memorie: più in alto è piccola e veloce, più in basso è grande, lenta e persistente.*

- **Volatile vs persistente:** RAM perde tutto allo spegnimento; SSD, HDD e USB no.
- **HDD vs SSD:** piatti magnetici e testina contro celle flash senza parti mobili.
- **Formato vs interfaccia:** forma (M.2, 2,5", 3,5") contro collegamento e protocollo (SATA, PCIe/NVMe, USB).
- **Frammentazione e TRIM:** su HDD i file sparsi rallentano la testina (serve deframmentare); su SSD non si deframmenta mai, si usa **TRIM**.
- **Danneggiamento:** settori danneggiati (fisici o logici), settori riallocati (di riserva), **SMART** (autodiagnosi, utile ma non infallibile: serve il backup).

<a id="s2-accensione-partizioni-e-dual-boot"></a>
### ✅ S2: Firmware, partizioni GPT/EFI e bootloader avviano i sistemi operativi

- **Staffetta del boot:** Accensione → Firmware (BIOS/UEFI su scheda madre) → POST → Bootloader (es. GRUB) → Kernel e servizi in RAM.
- **MBR vs GPT:** MBR sta in 512 byte, massimo 4 partizioni primarie e **2 TB**; GPT supera i 2 TB e ha copia di sicurezza.
- **Partizioni di avvio:** **EFI (ESP)** contiene i bootloader; poi partizione di sistema e partizione di ripristino.
- **UEFI e Linux:** ordine di avvio per partire da live USB; dual boot richiede spazio libero, condivisione della EFI e GRUB.

<a id="s3-virtualizzazione"></a>
### ✅ S3: L'hypervisor isola le macchine virtuali spartendo CPU, RAM e disco dell'host

- **Host** (PC vero), **Guest** (VM con il suo SO), **Hypervisor** (il gestore: Tipo 1 sull'hardware, Tipo 2 sopra il SO dell'host).
- **Risorse:** CPU a turni (*time-sharing*), RAM a fette fisse, disco virtuale come un file.
- **Isolamento vs limite:** i guest non si vedono fra loro, ma dipendono tutti dalla RAM e dalla CPU dell'host.

<a id="s4-pipelining-e-parallelismo"></a>
### ✅ S4: CISC/RISC, pipeline e più core accelerano l'esecuzione entro il limite di Amdahl e del GIL

- **CISC vs RISC:** istruzioni potenti vs istruzioni semplici; la lunghezza fissa RISC facilita la pipeline e il parallelismo.
- **Pipelining:** 5 stadi (`IF`, `ID`, `EX`, `MEM`, `WB`); non riduce la latenza della singola istruzione, aumenta il **throughput**. Nel modello ideale: $\text{cicli} = \text{stadi} + (\text{istruzioni} - 1)$.
- **Tre hazard:** strutturale (risorsa contesa), di dati (risultato non pronto), di controllo (salto).
- **Parallelismo:** concorrenza (a turno) contro parallelismo (insieme su più core); parallelismo sui dati vs sui compiti; **legge di Amdahl** (la parte sequenziale mette un limite).
- **Python:** il **GIL** blocca più thread di calcolo nello stesso processo → `threading`/`asyncio` per attese I/O, `multiprocessing` per calcoli pesanti.

---

<a id="collegamenti-fra-unità"></a>
## I collegamenti fra unità mostrano come lavorano insieme disco, VM e CPU

<a id="disco-partizioni-e-boot"></a>
### ✅ Un disco danneggiato o senza partizione EFI impedisce il boot del sistema

Un PC non si avvia se il disco non ha una mappa leggibile: il firmware UEFI cerca una tabella **GPT** e dentro di essa una **partizione EFI** in FAT32. Se sull'SSD si guasta il settore dove sta la tabella (e non c'è copia) o cancelli per sbaglio la partizione EFI, il sistema operativo è ancora intatto nella sua partizione, ma il PC dice *«No bootable device»*.

<a id="vm-concorrenza-e-python"></a>
### 🔍 La concorrenza su un solo core spiega sia le VM sia i thread sotto GIL Python

La parola **concorrenza** compare due volte con lo stesso principio:
- In **S3**, l'hypervisor fa avanzare due VM su un solo core alternandole migliaia di volte al secondo (*tempo condiviso*).
- In **S4**, Python con `threading` alterna più thread sullo stesso interprete per colpa del **GIL**.

In entrambi i casi, finché aspetti qualcosa (rete o disco) l'alternanza sembra velocissima; quando tutti chiedono calcolo puro insieme, il limite di un singolo core o del GIL si vede subito.

<a id="un-sintomo-quattro-unità"></a>
### 🔍 Un sintomo lento sul PC può nascere dal disco, dalla RAM o dalla CPU

🧪 **Caso.** Avvii il PC e noti due problemi: ci mette due minuti ad aprire i file e quando apri una VM Linux dentro Windows tutto scatta.

- Il ritardo sui file può venire da un **HDD frammentato** o con **settori danneggiati** (S1).
- Lo scatto della VM viene quasi sempre dalla **RAM dell'host satura** o dalla CPU condivisa (S3).
- Prima di cambiare pezzi, guardi Gestione attività e stato **SMART**: *non si indovina senza un dato*.

---

<a id="esercizi-per-fissare"></a>
## Esercizi per fissare i concetti prima della verifica

<a id="riordina-e-diagnostica"></a>
### ✅ Riordina il boot e diagnostica disco o virtualizzazione

1. **✏️ Riordina il boot (S2).** Scrivi nella giusta sequenza: *GRUB mostra il menu · Il kernel avvia la rete · Premi il pulsante · Il firmware esegue il POST · Il bootloader carica il kernel in RAM*.
<details>
<summary>🃏 <b>Soluzione</b></summary>
1) Premi il pulsante · 2) Il firmware esegue il POST · 3) GRUB mostra il menu · 4) Il bootloader carica il kernel in RAM · 5) Il kernel avvia la rete.
</details>
2. **✏️ Diagnostica il disco (S1).** Un amico vuole deframmentare il suo nuovo SSD NVMe perché «così va più veloce». Spiegagli in tre righe perché è una cattiva idea e che cosa fa invece il sistema operativo.
<details>
<summary>🃏 <b>Soluzione</b></summary>
Un SSD non ha testine meccaniche che si spostano: leggere celle non contigue non lo rallenta quasi per nulla. Deframmentare riscriverebbe gigabyte di dati consumando inutilmente le celle flash. Il sistema operativo usa invece il comando <b>TRIM</b> per avvisare il controllore di quali blocchi sono liberi.
</details>
3. **✏️ Scegli per Linux (S2–S3).** Un compagno ha un portatile con 8 GB di RAM e vuole provare Linux per un mese senza rischiare i suoi file di scuola. Confronta dual boot e macchina virtuale su rischio, prestazioni e facilità di rimozione.
<details>
<summary>🃏 <b>Soluzione</b></summary>
Consiglio la <b>macchina virtuale</b> (con 2–3 GB di RAM assegnati): il disco è un singolo file isolato, quindi il rischio per i file di Windows è nullo e per rimuoverla basta chiuderla e cancellare il file. Il dual boot offrirebbe prestazioni piene ma tocca le partizioni del disco ed è più delicato da rimuovere.
</details>

<a id="prevedi-e-scegli"></a>
### 🔍 Prevedi cicli, hazard, legge di Amdahl e strumenti Python

4. **✏️ Pipeline e hazard (S4).** Data la sequenza `LOAD R1, [20]` seguita da `ADD R2, R1, R3` e `BEQ R2, R0, fine`: individua quali hazard compaiono e calcola quanti cicli richiederebbero 4 istruzioni su 5 stadi nel modello ideale (senza hazard).
<details>
<summary>🃏 <b>Soluzione</b></summary>
Compaiono un <b>hazard di dati</b> tra <code>LOAD R1</code> e <code>ADD R2, R1, R3</code> (e di nuovo su <code>R2</code> tra <code>ADD</code> e <code>BEQ</code>), più un <b>hazard di controllo</b> sul salto condizionato <code>BEQ</code>. Nel modello ideale, 4 istruzioni su 5 stadi richiedono <code>5 + (4 - 1) = 8 cicli</code>.
</details>
5. **✏️ Python e Amdahl (S4).** Uno script Python deve scaricare 100 file da internet e poi sommare tutti i risultati in un'unica lista finale. Quale parte conviene parallelizzare con `ThreadPoolExecutor`? E perché aggiungere 16 core non azzera comunque il tempo totale?
<details>
<summary>🃏 <b>Soluzione</b></summary>
Conviene parallelizzare con <code>ThreadPoolExecutor</code> lo <b>scaricamento dei 100 file</b>, perché è un lavoro <i>I/O-bound</i> dominato dall'attesa di rete. Aggiungere 16 core non azzera il tempo totale per la <b>legge di Amdahl</b>: la fase sequenziale finale di raccolta e somma resta comunque un limite minimo non comprimibile (oltre ai limiti della rete).
</details>

<a id="mazzo-misto-finale"></a>
<a id="flashcard-per-dispensa"></a>
## Flashcard divise per dispensa

Le 40 carte sono raccolte in quattro mazzi separati. Apri il gruppo della dispensa che stai ripassando; ogni risposta resta nascosta finché non apri la carta.

### 💾 S1 · Memorie di massa

Dispensa: [S1 - Memorie di massa](./%28STU%29%203EI%20nov-dic%20S1%20-%20Memorie%20di%20massa.md)

<details>
<summary>🃏 <b>1. Che differenza c'è fra memoria volatile e memoria persistente?</b></summary>
La volatile (es. RAM) si svuota quando manca la corrente; la persistente (SSD, HDD) conserva i dati anche a PC spento.
</details>

<details>
<summary>🃏 <b>2. Perché su un SSD non si fa la deframmentazione?</b></summary>
Perché non ha testine mobili (nessun guadagno di tempo) e le scritture inutili consumano le celle flash.
</details>

<details>
<summary>🃏 <b>3. Che cosa fa il comando TRIM?</b></summary>
Avvisa il controllore dell'SSD quali blocchi sono stati cancellati dal sistema operativo, così può prepararli per future scritture.
</details>

<details>
<summary>🃏 <b>4. Che differenza c'è fra formato e interfaccia di un disco?</b></summary>
Il formato è la forma fisica (es. M.2, 2,5"), l'interfaccia è il collegamento e protocollo di comunicazione (es. SATA, PCIe/NVMe).
</details>

<details>
<summary>🃏 <b>5. Perché un SSD da 512 GB viene mostrato come circa 477 GB dal sistema operativo?</b></summary>
Perché i produttori usano multipli di 1000 (GB) e il sistema operativo conta spesso in multipli di 1024 (GiB).
</details>

<details>
<summary>🃏 <b>6. Che differenza c'è fra un settore danneggiato fisico e uno logico?</b></summary>
Quello fisico è un danno permanente del supporto (spesso sostituito con un settore riallocato); quello logico è una corruzione dei dati recuperabile riscrivendo il settore.
</details>

<details>
<summary>🃏 <b>7. Perché SMART non sostituisce il backup?</b></summary>
Perché molti dischi si guastano all'improvviso senza che i contatori SMART abbiano segnalato errori in anticipo.
</details>

<details>
<summary>🃏 <b>8. Perché cancellare un file non lo fa sparire subito dal disco?</b></summary>
Perché il file system toglie la voce dal catalogo, ma i dati possono restare finché non vengono sovrascritti. Su SSD, TRIM segnala i blocchi non più usati: il controllore può recuperarli in seguito, quindi il recupero dei dati diventa meno affidabile.
</details>

<details>
<summary>🃏 <b>9. Richiamo da ottobre: perché un programma su disco viene copiato in RAM prima di partire?</b></summary>
Perché la CPU preleva le istruzioni dalla RAM, che è ordini di grandezza più veloce della memoria di massa.
</details>

### 🚀 S2 · Dall'accensione al sistema operativo

Dispensa: [S2 - Dall'accensione al sistema operativo](./%28STU%29%203EI%20nov-dic%20S2%20-%20Dall%27accensione%20al%20sistema%20operativo.md)

<details>
<summary>🃏 <b>1. Che cos'è il firmware e dove risiede?</b></summary>
Il primo programma che parte all'accensione, salvato in una memoria non volatile sulla scheda madre.
</details>

<details>
<summary>🃏 <b>2. Qual è il limite massimo di capacità di uno schema MBR?</b></summary>
Circa 2 TB (e al massimo 4 partizioni primarie).
</details>

<details>
<summary>🃏 <b>3. Che cos'è una live USB?</b></summary>
Una chiavetta avviabile che permette di provare Linux senza installarlo. Il sistema può lavorare in RAM, ma il disco interno resta accessibile e può essere modificato se si sceglie di farlo.
</details>

<details>
<summary>🃏 <b>4. A che cosa serve la partizione EFI (ESP)?</b></summary>
Contiene i bootloader dei sistemi operativi installati in modalità UEFI.
</details>

<details>
<summary>🃏 <b>5. Che cosa controlla il POST all'accensione?</b></summary>
Verifica che i componenti essenziali (CPU, RAM, periferiche di base) rispondano correttamente prima di caricare il bootloader.
</details>

<details>
<summary>🃏 <b>6. Che cos'è GRUB?</b></summary>
Il bootloader usato da molte distribuzioni Linux che permette di scegliere quale sistema avviare in dual boot.
</details>

<details>
<summary>🃏 <b>7. Come entra il dual boot nella partizione EFI?</b></summary>
Linux non crea una seconda partizione EFI: aggiunge il file di GRUB dentro la stessa partizione EFI già usata da Windows.
</details>

<details>
<summary>🃏 <b>8. Che differenza c'è fra partizione e file system?</b></summary>
La partizione è una divisione logica del disco; il file system è l'organizzazione di file e cartelle dentro quella partizione.
</details>

<details>
<summary>🃏 <b>9. Perché «Arresta il sistema» con Avvio rapido su Windows può dare fastidio in dual boot?</b></summary>
Perché Windows non chiude del tutto il file system ma salva lo stato del kernel su disco, lasciando la partizione bloccata per Linux.
</details>

<details>
<summary>🃏 <b>10. Qual è il rischio principale del dual boot rispetto a una macchina virtuale?</b></summary>
Un errore nel ridimensionare o scegliere le partizioni può cancellare Windows e i dati; nella VM il disco è solo un file isolato.
</details>

<details>
<summary>🃏 <b>11. Che cosa significano le sigle CSM e Secure Boot nel setup UEFI?</b></summary>
Secure Boot controlla la firma digitale del bootloader all'avvio; CSM attiva la modalità di compatibilità per vecchi sistemi BIOS/MBR.
</details>

### 🖥️ S3 · Virtualizzazione

Dispensa: [S3 - Virtualizzazione](./%28STU%29%203EI%20nov-dic%20S3%20-%20Virtualizzazione.md)

<details>
<summary>🃏 <b>1. Chi è l'hypervisor?</b></summary>
Il software che crea le macchine virtuali e distribuisce loro CPU, RAM e disco dell'host.
</details>

<details>
<summary>🃏 <b>2. Che cos'è un guest?</b></summary>
La macchina virtuale con dentro il proprio sistema operativo, ospitata da un host.
</details>

<details>
<summary>🃏 <b>3. Perché una macchina virtuale non crea risorse fisiche aggiuntive per il PC host?</b></summary>
Perché usa CPU, RAM e disco già presenti nell'host e li gestisce tramite l'hypervisor. Può risultare rapida in alcuni compiti, ma non aggiunge risorse hardware.
</details>

<details>
<summary>🃏 <b>4. Che differenza c'è fra hypervisor di tipo 1 e di tipo 2?</b></summary>
Il tipo 1 gira direttamente sull'hardware (data center); il tipo 2 è un programma sopra il sistema operativo dell'host (PC di casa).
</details>

<details>
<summary>🃏 <b>5. Come è rappresentato il disco di una VM sull'host?</b></summary>
È un normale file (es. `.vdi`) salvato dentro una cartella del disco dell'host.
</details>

<details>
<summary>🃏 <b>6. Che cosa succede se tutte le VM accese chiedono più RAM di quella fisica dell'host?</b></summary>
L'hypervisor rifiuta l'avvio della nuova VM oppure usa il disco come riserva e tutto rallenta drasticamente.
</details>

### 🏭 S4 · Pipelining, parallelismo e set di istruzioni

Dispensa: [S4 - Pipelining, parallelismo e set di istruzioni](./%28STU%29%203EI%20nov-dic%20S4%20-%20Pipelining%2C%20parallelismo%20e%20set%20di%20istruzioni.md)

<details>
<summary>🃏 <b>1. Che cos'è la latenza in una pipeline?</b></summary>
Il tempo che passa dall'inizio alla fine di una singola istruzione; la pipeline non la riduce.
</details>

<details>
<summary>🃏 <b>2. Che differenza c'è fra concorrenza e parallelismo?</b></summary>
La concorrenza alterna più lavori su una risorsa; il parallelismo li esegue nello stesso istante su più unità di calcolo.
</details>

<details>
<summary>🃏 <b>3. Quali sono i cinque stadi della pipeline classica?</b></summary>
IF (prelievo), ID (decodifica), EX (esecuzione), MEM (accesso memoria), WB (scrittura risultato).
</details>

<details>
<summary>🃏 <b>4. Che cos'è il GIL in Python?</b></summary>
Nelle build standard di CPython con GIL attivo, è il lucchetto globale che permette a un solo thread alla volta di eseguire codice Python nello stesso processo.
</details>

<details>
<summary>🃏 <b>5. Che cos'è un core fisico rispetto a un thread?</b></summary>
Il core è l'unità di calcolo hardware nella CPU; il thread è un flusso di esecuzione software dentro un programma.
</details>

<details>
<summary>🃏 <b>6. Perché la lunghezza fissa delle istruzioni RISC aiuta la pipeline?</b></summary>
Perché la CPU sa subito dove inizia l'istruzione successiva prima ancora di finire la decodifica della prima.
</details>

<details>
<summary>🃏 <b>7. Quanti cicli servono a 5 istruzioni su 5 stadi nel modello ideale?</b></summary>
9 cicli: 5 + (5 - 1) = 9 (contro 25 senza pipeline).
</details>

<details>
<summary>🃏 <b>8. Che differenza c'è fra hazard di dati e hazard di controllo?</b></summary>
Quello di dati nasce quando un'istruzione aspetta un risultato non ancora pronto; quello di controllo nasce da un salto che rende incerta l'istruzione successiva.
</details>

<details>
<summary>🃏 <b>9. Che cos'è il forwarding nella pipeline?</b></summary>
Il passaggio diretto di un risultato appena calcolato allo stadio che lo aspetta, senza attendere la scrittura nel registro.
</details>

<details>
<summary>🃏 <b>10. Quando usi ThreadPoolExecutor e quando ProcessPoolExecutor in Python?</b></summary>
ThreadPoolExecutor per attese di rete o disco (I/O-bound); ProcessPoolExecutor per calcoli pesanti su più core (CPU-bound, aggira il GIL).
</details>

<details>
<summary>🃏 <b>11. Che cosa dice in parole semplici la legge di Amdahl?</b></summary>
Che la parte sequenziale di un programma limita il guadagno massimo ottenibile aggiungendo altri core.
</details>

<details>
<summary>🃏 <b>12. Che cos'è una race condition?</b></summary>
Un errore che nasce quando due thread leggono e modificano lo stesso dato condiviso nello stesso momento senza un lock.
</details>

<details>
<summary>🃏 <b>13. Perché il tempo di CPU per un programma RISC può essere ottimo anche se usa più istruzioni di un CISC?</b></summary>
Perché istruzioni più semplici permettono pipeline più scorrevoli, decodificatori meno complessi e meno stalli.
</details>

<details>
<summary>🃏 <b>14. Che cos'è il parallelismo sui dati rispetto al parallelismo sui compiti?</b></summary>
Sui dati: stessa operazione applicata a dati diversi su più core; sui compiti: operazioni diverse eseguite in contemporanea su più core.
</details>

---

## 🚪 Uscita

Scrivi su un foglio tre punti che sai spiegare a un compagno senza guardare le dispense e **un** argomento su cui hai ancora un dubbio da rivedere prima della verifica.

---

## 📚 Fonti

- Dispense [S1](./%28STU%29%203EI%20nov-dic%20S1%20-%20Memorie%20di%20massa.md), [S2](./%28STU%29%203EI%20nov-dic%20S2%20-%20Dall%27accensione%20al%20sistema%20operativo.md), [S3](./%28STU%29%203EI%20nov-dic%20S3%20-%20Virtualizzazione.md) e [S4](./%28STU%29%203EI%20nov-dic%20S4%20-%20Pipelining%2C%20parallelismo%20e%20set%20di%20istruzioni.md).
- Immagine gerarchia memorie: *Computer Memory Hierarchy*, Danlash (en.wikipedia), pubblico dominio, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Computer_Memory_Hierarchy.svg).

---

⬅️ [S4 - Pipelining, parallelismo e set di istruzioni](./%28STU%29%203EI%20nov-dic%20S4%20-%20Pipelining%2C%20parallelismo%20e%20set%20di%20istruzioni.md) · 🏠 [Indice](../README.md)

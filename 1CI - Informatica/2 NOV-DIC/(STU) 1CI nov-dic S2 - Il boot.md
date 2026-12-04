⬅️ [S1 - Il sistema operativo](%28STU%29%201CI%20nov-dic%20S1%20-%20Il%20sistema%20operativo.md) · 🏠 [Indice](../README.md) · [S3 - Dal relè alle porte](%28STU%29%201CI%20nov-dic%20S3%20-%20Dal%20rel%C3%A8%20alle%20porte.md) ➡️

# 🔌 Il boot

**1CI · Novembre-Dicembre · S2 · Teoria**
⏱️ **Tempo di studio: circa 20 minuti per i soli ✅** · 🔍 altri 10 · 🤓 facoltativo · nessun compito a casa obbligatorio.

> **Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo, per curiosi · 📜 storia · 🧪 esempio · ✏️ da fare · ⚠️ errore comune · 🎮 gioco · 🛠️ strumento · 💭 da pensare · 🚪 uscita · 🃏 flashcard: rispondi a voce, poi apri per controllare

<img src="Allegati/1ci-nov-dic-s2-il-boot-mappa-html-1.svg" alt="Mappa mentale: Il boot" width="100%">

## 📜 Chi avvia chi?

In S1 hai visto che il sistema operativo mette in ordine tutto. Ora un problema da detective. Quando premi il pulsante di accensione, il sistema operativo sta sul disco e la RAM è **vuota**. Il processore sa soltanto eseguire istruzioni, ma in quel momento non sa dove trovarle. Per far partire il sistema operativo serve un programma già pronto. Ma anche quel programma deve essere avviato da un altro programma, e così via all'infinito. È il problema dell'uovo e della gallina: chi viene per primo?

I primi computer lo risolvevano a mano. Sull'IBM 701 (1952) l'operatore sceglieva con una manopola da dove leggere (schede, nastro o tamburo magnetico) e premeva «Load». La macchina leggeva una prima parola, che le diceva come leggere tutte le altre. Poi arrivò una soluzione più elegante: le memorie **ROM**. Una ROM è una memoria che tiene un programma di avvio e non lo cancella, nemmeno quando manca la corrente.

<img src="Allegati/ibm-701-console.jpg" width="260" alt="Pannello di comando dell'IBM 701, con lampadine, interruttori e la manopola Load Selector in basso a sinistra">

*Didascalia: la console di un IBM 701. In basso a sinistra, la manopola «Load Selector» sceglieva da dove leggere il primo programma.*

🎮 **In classe facciamo la staffetta:** cinque di voi sono i cinque passi del boot, io premo il pulsante.

## 🪜 La staffetta del boot

### ✅ Cinque passaggi

✏️ **Richiamo da S1 (1 min).** Ricordi che cosa fa il kernel? Rispondi a voce prima di continuare: tra poco entra in scena.
<details>
<summary>🃏 <b>Soluzione</b></summary>
Il kernel è il nucleo del sistema operativo: comanda direttamente l'hardware, gestisce memoria, processore e dispositivi, e protegge i dati dei programmi. Se hai detto una di queste cose, va bene.
</details>

🧪 **Prevedi.** Accendi il computer: la RAM è vuota e il sistema operativo è sul disco. Da dove prende il processore le sue prime istruzioni? Scrivi un'ipotesi in una riga.

Il **boot** (avvio) è la sequenza di passaggi che porta dal pulsante di accensione al sistema pronto all'uso. È come una **staffetta**: in una staffetta ogni corridore passa il testimone al successivo; nel boot ogni programma avvia il programma successivo, che è più grande, e poi gli lascia il posto. Qui l'analogia smette di valere: in una staffetta i corridori sono alla pari, mentre nel boot ogni stadio è più capace del precedente.

Firm = fermo, fisso

| Passo | Chi lavora            | Che cosa fa                                                            |
| ----- | --------------------- | ---------------------------------------------------------------------- |
| 1     | **Accensione**        | Il processore parte sempre da un indirizzo fisso, dove sta il firmware. |
| 2     | **Firmware**          | Controlla che l'hardware risponda e cerca il bootloader.               |
| 3     | **Bootloader**        | Trova il kernel sul disco e lo copia in RAM.                           |
| 4     | **Kernel**           | Parte e prepara memoria, scheduler e driver (come in S1).              |
| 5     | **Servizi e accesso** | Partono i programmi in secondo piano; compare la schermata di accesso. |

*Didascalia: cinque passaggi, ognuno prepara il successivo.*

⚠️ **Errore comune.** Quando lo schermo si accende, il boot non è finito. La schermata di accesso è l'**ultimo** passo.

<details>
<summary>🃏 <b>Che cos'è il boot?</b></summary>
La sequenza di passaggi che porta dal pulsante di accensione al sistema pronto all'uso.
</details>
<details>
<summary>🃏 <b>Quali sono i cinque passaggi del boot, in ordine?</b></summary>
Accensione, firmware, bootloader, kernel, servizi e accesso utente.
</details>

### ✅ Firmware: il primo programma

Il **firmware** è un programma che sta sulla scheda madre, in una memoria che **non si cancella** quando togli la corrente. Quando premi il pulsante di accensione, il processore parte sempre dallo stesso indirizzo, e lì c'è il firmware. Questa è la soluzione all'uovo e alla gallina: il primo programma è già scritto in una memoria permanente, quindi non serve che un altro programma lo avvii. Sul telefono questo primo programma si chiama spesso *boot ROM*.

Il firmware ha due nomi da conoscere: **BIOS** (il nome storico) e **UEFI** (il successore moderno). Non devi entrare nelle impostazioni del firmware. Ti basta sapere che BIOS e UEFI sono due versioni dello stesso programma, con lo stesso compito.

<img src="Allegati/bios-chip-thinkpad.jpg" width="420" alt="Piccolo chip nero con otto zampe saldato su una scheda madre verde">

*Didascalia: il chip del firmware sulla scheda madre di un portatile. Il programma di avvio sta in questo piccolo rettangolo scuro.*

<details>
<summary>🃏 <b>Che cos'è il firmware?</b></summary>
Il programma che parte per primo, memorizzato in una memoria che non si cancella senza corrente.
</details>
<details>
<summary>🃏 <b>Qual è la differenza fra BIOS e UEFI?</b></summary>
Fanno lo stesso compito: BIOS è il nome storico, UEFI il successore moderno.
</details>

### 🔍 Il test dell'hardware

Prima di andare avanti, il firmware controlla che il processore, la RAM e le altre parti rispondano. Questo controllo si chiama **POST** (*Power-On Self-Test*, cioè «autotest all'accensione»). Se qualcosa non va, molti PC emettono dei bip o accendono delle spie. Sono messaggi in codice, pensati per chi ripara il computer.

### ✅ Bootloader e kernel

Il firmware sa cercare un programma d'avvio, ma non sa dove sta il tuo sistema operativo. Lo sa invece il **bootloader**, un piccolo programma che **trova il kernel sul disco e lo carica in RAM**. Il kernel è il nucleo del SO. Appena è in RAM, il kernel parte e prepara memoria, scheduler e driver.

### 🔍 Più sistemi sullo stesso computer

Alcuni PC hanno due sistemi installati, per esempio Windows e Linux. In questo caso il bootloader mostra un menu, e carica il kernel del sistema che scegli tu.

<details>
<summary>🃏 <b>Che cosa fa il bootloader?</b></summary>
Trova il kernel sul disco e lo carica in RAM.
</details>
<details>
<summary>🃏 <b>Perché il firmware non carica direttamente il kernel?</b></summary>
Perché non sa dove sta il tuo sistema operativo: lo trova il bootloader.
</details>

### ✅ Servizi e accesso

Quando il kernel è pronto, avvia i **servizi**. Un servizio è un programma che lavora in secondo piano, senza finestra: per esempio quello della rete, quello dell'audio e quello degli aggiornamenti. Solo alla fine compare la schermata di blocco o di accesso. Sul telefono, dal pulsante a questa schermata passano di solito da pochi secondi a circa un minuto (valore tipico: varia da modello a modello).

<details>
<summary>🃏 <b>Che cos'è un servizio?</b></summary>
Un programma che lavora in secondo piano, senza finestra, come la rete o l'audio.
</details>

### 🔍 Perché a stadi

Perché non scrivere un unico programma d'avvio, grande e completo? Perché il primo programma che parte deve stare in una piccola memoria fissa e deve partire senza l'aiuto di nessun altro. Quindi può essere solo piccolo e semplice. Per questo il boot procede a stadi, come quando si costruisce un ponte: prima si tende una corda, poi una fune più robusta, poi si costruisce il ponte. Ogni stadio prepara il terreno a quello successivo, che è più grande. C'è anche un secondo vantaggio: il kernel si può aggiornare con facilità, mentre il firmware cambia di rado.

## 🔄 Spegnere, riavviare, avviare

### ✅ Avvio a freddo e riavvio

L'**avvio a freddo** parte da computer spento. Il **riavvio** chiude il sistema e lo fa ripartire **senza togliere la corrente**. In tutti e due i casi il computer rifà tutta la staffetta, dal firmware alla schermata di accesso.

Per questo funziona la frase più famosa dell'assistenza tecnica: «hai provato a spegnere e riaccendere?». Il boot riporta la macchina a uno stato iniziale pulito, e spesso i problemi dovuti a un programma incastrato spariscono.

💭 Molti aggiornamenti richiedono un riavvio, perché modificano file che il sistema sta usando in quel momento. Aggiornare ti protegge dai difetti, ma ti obbliga a fidarti di chi ti manda l'aggiornamento: ritorna il tema dei permessi di S1.

<details>
<summary>🃏 <b>Che differenza c'è fra avvio a freddo e riavvio?</b></summary>
L'avvio a freddo parte da spento; il riavvio chiude il sistema e lo rifà partire senza togliere corrente.
</details>

### 🔍 Che cosa si perde e che cosa no

Quando spegni il computer, alcune memorie perdono i dati e altre li conservano. La tabella mostra che cosa succede:

| Dove | Dopo lo spegnimento |
| --- | --- |
| **RAM** | Si svuota: processi e documenti non salvati sono persi. |
| **Disco** | Resta: file, bootloader e kernel sono ancora lì. |
| **Firmware** | Resta: sta in una memoria che non si cancella. |

⚠️ **Errore comune.** Qualcuno pensa che «spegnere cancella tutto». Non è così: dipende da dove stanno i dati. Quelli in RAM spariscono, quelli sul disco restano.

### 🤓 Avvio rapido di Windows

Su molti PC Windows il comando «Arresta» non fa uno spegnimento completo, se è attivo l'*avvio rapido*. Con l'avvio rapido Windows salva sul disco lo stato del kernel, e alla riaccensione lo ricarica per ripartire più in fretta. Il comando «Riavvia», invece, fa sempre un avvio completo. Per questo, quando un PC fa i capricci, riavviare è spesso meglio che spegnere e riaccendere.

## 📜 Origine e protezione

### 🤓 Perché si chiama boot

*Boot* è l'abbreviazione di *bootstrap*. Viene dall'espressione inglese *to pull oneself up by one's bootstraps*, cioè «sollevarsi tirandosi per i lacci degli stivali»: un'impresa impossibile. L'espressione descrive bene il problema di partenza: far partire un computer usando un programma che ancora non c'è. Il primo uso attestato della parola abbreviata è del 1975.

### 🤓 Avvio protetto

Molti PC moderni hanno il **Secure Boot** (avvio protetto). Prima di eseguire il bootloader, il firmware controlla la sua firma digitale, cioè un sigillo che garantisce chi lo ha scritto. Così un programma dannoso non può installarsi prima del sistema operativo.

## ✏️ Metti alla prova

1. **Riordina la staffetta (✅, 3 min).** Metti in ordine questi cartelli:
   - A. Il bootloader carica il kernel in RAM.
   - B. Premi il pulsante di accensione.
   - C. Il firmware controlla l'hardware.
   - D. Compare la schermata di blocco.
   - E. Il kernel avvia i servizi.
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Ordine: B, C, A, E, D. Prima premi il pulsante (B); poi parte il firmware, che controlla l'hardware (C); poi il bootloader carica il kernel (A); poi il kernel avvia i servizi (E); alla fine compare la schermata di blocco (D), che è l'ultimo passo.
   </details>
2. **Trova l'errore (✅, 3 min).** Ognuna di queste tre frasi è sbagliata. Riscrivila in modo corretto: «Il bootloader è il primo programma che parte.» · «Il kernel parte prima del firmware.» · «Il firmware si cancella quando spegni il PC.»
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Prima frase: il primo programma che parte è il firmware; il bootloader parte dopo di lui. Seconda frase: il kernel parte dopo il firmware, perché è il bootloader a caricarlo in RAM, e il bootloader viene avviato dal firmware. Terza frase: il firmware sta in una memoria che non si cancella, quindi resta anche quando spegni il PC.
   </details>
3. **Il documento perso (🔍, 3 min).** Scrivi un testo senza salvarlo e il PC si riavvia da solo. Dopo il riavvio il testo non c'è più, ma le foto sono intatte. Spiega perché, usando le parole *RAM* e *disco*.
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Il testo non salvato era soltanto nella RAM, e la RAM si svuota quando il PC si riavvia. Le foto invece erano salvate sul disco, e il disco conserva i dati anche senza corrente.
   </details>
4. **Sistema non trovato (🔍, 3 min).** Un PC mostra il messaggio «sistema operativo non trovato». Quale passaggio della staffetta si è interrotto? Perché sappiamo che non si è interrotto il passaggio prima?
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Si è interrotto il passaggio del bootloader, che deve trovare il kernel sul disco e caricarlo (o il passaggio in cui il firmware cerca il bootloader). Il passaggio prima, cioè l'avvio del firmware, ha funzionato: lo sappiamo perché il PC è acceso e riesce a mostrare un messaggio.
   </details>
5. **Il tuo dispositivo (🛠️, facoltativo, 3 min).** Cronometra quanti secondi passano dal pulsante di accensione alla schermata di blocco. Confrontate i tempi in classe e ipotizzate perché cambiano (i valori sono approssimati).
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   I tempi dipendono dal tuo dispositivo, quindi non c'è un numero giusto: di solito vanno da pochi secondi a circa un minuto. Possibili ragioni delle differenze: la velocità del disco, la quantità di servizi da avviare, il modello di telefono o di PC.
   </details>

**🚪 Uscita.** Rispondi in una frase: perché il computer ha bisogno di un programma che sta in una memoria che non si cancella?
<details>
<summary>🃏 <b>Soluzione</b></summary>
Perché all'accensione la RAM è vuota e il processore ha bisogno di un primo programma già pronto: il firmware, che sta in una memoria permanente, è l'unico che può partire senza che un altro programma lo avvii.
</details>

## 🔗 Dove andiamo

La staffetta parte da un piccolo chip. Ma come fa un pezzo di silicio, fatto di sola elettricità, a eseguire istruzioni? Nelle prossime settimane **scendiamo sotto il sistema operativo e il firmware**: partiamo da un interruttore che decide.

## 📚 Fonti e risorse

- [Booting (Wikipedia, in inglese)](https://en.wikipedia.org/wiki/Booting): la storia del boot, dal caricamento a mano alle ROM. Leggi l'introduzione e la sezione sui primi computer.
- [Firmware (Wikipedia)](https://it.wikipedia.org/wiki/Firmware): che cos'è il firmware e dove sta. Leggi solo l'inizio.
- [UEFI (Wikipedia)](https://it.wikipedia.org/wiki/Unified_Extensible_Firmware_Interface): il successore del BIOS. Leggi solo l'introduzione.
- **Crediti immagini:**
  - «IBM 701 console», di Dan, licenza [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), da [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:IBM_701console.jpg).
  - «BIOS chip MXIC 25L6406E on a ThinkPad X220 motherboard», di Siarhei Besarab, licenza [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), da [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:BIOS_chip_MXIC_25L6406E_on_a_ThinkPad_X220_motherboard_%28FRU_04W3286%29.jpg).

---

⬅️ [S1 - Il sistema operativo](%28STU%29%201CI%20nov-dic%20S1%20-%20Il%20sistema%20operativo.md) · 🏠 [Indice](../README.md) · [S3 - Dal relè alle porte](%28STU%29%201CI%20nov-dic%20S3%20-%20Dal%20rel%C3%A8%20alle%20porte.md) ➡️

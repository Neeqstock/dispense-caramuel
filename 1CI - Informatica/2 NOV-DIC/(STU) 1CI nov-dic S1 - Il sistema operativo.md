🏠 [Indice](../README.md) · [S2 - Il boot](%28STU%29%201CI%20nov-dic%20S2%20-%20Il%20boot.md) ➡️

# 🎛️ Il sistema operativo

**1CI · Novembre-Dicembre · S1 · Teoria**
⏱️ **Tempo di studio: circa 20 minuti per i soli ✅** · 🔍 altri 10 · 🤓 facoltativo · nessun compito a casa obbligatorio.

>**Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo, per curiosi · 📜 storia · 🧪 esempio · ✏️ da fare · ⚠️ errore comune · 🎮 gioco · 🛠️ strumento · 🔧 lo faremo in laboratorio · 💭 da pensare · 🚪 uscita · 🃏 flashcard: rispondi a voce, poi apri per controllare

<img src="Allegati/1ci-nov-dic-s1-il-sistema-operativo-mappa-html-1.svg" alt="Mappa mentale: Il sistema operativo" width="100%">

## 📜 Un programma alla volta

Negli anni Cinquanta un computer occupava una stanza e costava moltissimo. Lo usava una persona alla volta. Arrivavi con le tue schede perforate, un operatore le caricava, la macchina lavorava, poi toccava a un altro. Fra un lavoro e l'altro il computer restava fermo ad aspettare gli esseri umani. Era un enorme spreco.

Qualcuno ebbe un'idea: scrivere un programma che faccia il lavoro dell'operatore, cioè caricare un lavoro dopo l'altro senza che una persona debba intervenire. Così nacquero i primi **sistemi operativi**.

Oggi il tuo telefono fa quello che allora sembrava magia: la musica va, arriva un messaggio, la mappa si aggiorna, tutto nello stesso momento. Chi mette ordine in tutto questo? In questa dispensa lo scopri. Scopri anche un trucco curioso: ogni programma crede di avere il computer tutto per sé, ma non è vero. Il sistema operativo gli fa credere così.

🎮 **In classe giochiamo al ristorante:** voi siete i programmi, io il sistema operativo.

![[image.webp]]
*Una scheda perforata*

![[image-2.webp|7![[image-3.webp|411]]
*Un computer che occupa un'intera stanza: un ENIAC del 1945-1946*

## 🧭 Che cos'è

### ✅ Il regista fra hardware e programmi
#fatto👍 

**Il problema.** Un computer ha parti con compiti diversi: il processore fa i calcoli, la RAM tiene a mente i dati mentre il computer lavora, il disco conserva i file, lo schermo mostra le immagini. Immagina che ogni programma comandasse queste parti da solo. Due programmi potrebbero provare a scrivere sullo stesso disco nello stesso istante, e i loro dati si mescolerebbero. Serve qualcuno che metta ordine e decida chi usa che cosa.

Questo qualcuno è il **sistema operativo** (SO). È il **software di base** del computer: un programma che gestisce le risorse della macchina (processore, memoria, disco, schermo) e offre servizi agli altri programmi, come «salva questo file». Esempi: Windows, macOS, Linux, Android, iOS.

🧪 **Un'analogia, con un limite.** Il SO è come il direttore di un ristorante: non cucina, ma decide chi usa il forno e quando, perché senza di lui i cuochi litigherebbero per il forno. Il limite: un direttore pensa e decide da solo, invece il SO segue soltanto regole scritte da persone.

<table>
  <tr>
    <td valign="middle"><img src="Allegati/livelli-sistema-operativo.svg" width="180" alt="Quattro livelli: utente, applicazioni, sistema operativo, hardware"></td>
    <td valign="middle">
      👤 <b>User</b> (utente): tocchi, clicchi, scrivi<br>
      📱 <b>Application</b> (programmi): browser, messaggi, giochi<br>
      🎛️ <b>Operating system</b>: Android, iOS, Windows, macOS, Linux<br>
      🔌 <b>Hardware</b>: processore, RAM, disco, schermo, microfono
    </td>
  </tr>
</table>

*Didascalia: i programmi non toccano l'hardware; passano dal sistema operativo. Le etichette dell'immagine sono in inglese.*

Nello schema ogni livello parla soltanto con quello vicino. Tu tocchi il telefono e usi un programma; il programma chiede un servizio al sistema operativo; il sistema operativo comanda l'hardware.

Il SO fa quattro lavori. Le prossime sezioni li guardano uno per uno. La tabella dice che cosa gestisce, quale problema risolve e che cosa vedi sul telefono:

| Che cosa gestisce | Domanda a cui risponde           | Esempio sul telefono                     |
| ----------------- | -------------------------------- | ---------------------------------------- |
| **Processore**    | Chi lavora adesso?               | La musica e i messaggi vanno insieme.    |
| **Memoria**       | Dove sta ogni programma?         | Due app aperte non si mescolano.         |
| **File**          | Dove finisce ogni dato?          | La foto resta nella galleria.            |
| **Periferiche**   | Come si parla con i dispositivi? | Le cuffie funzionano appena le colleghi. |

(Le **periferiche** sono i dispositivi collegati al computer: tastiera, mouse, cuffie, stampante.)

⚠️ **Errori comuni.** Qualcuno dice «Windows è il computer». Non è vero: Windows è un software, e gira sul computer. Qualcuno dice «il SO è un programma come gli altri». È un programma, ma è speciale: è quello che comanda direttamente l'hardware, mentre gli altri programmi devono chiedere a lui.

<details>
<summary>🃏 <b>Che cos'è il sistema operativo?</b></summary>
Il software di base che gestisce le risorse della macchina e offre servizi ai programmi.
</details>
<details>
<summary>🃏 <b>Quali quattro lavori fa il sistema operativo?</b></summary>
Gestisce il processore, la memoria, i file e le periferiche.
</details>

## 🧱 Kernel e interfaccia

✅ Il kernel

**Il kernel** è il **nucleo** del sistema operativo: è la parte che comanda direttamente l'hardware (RAM, processore, disco, tastiera, schermo) e resta sempre in memoria finché il computer è acceso. È la parte più importante del SO, ma tu non la vedi e non ci parli direttamente.

Per capire il kernel, pensa al **capo reparto** di una grande fabbrica. Come lui, il kernel ha quattro caratteristiche:
- Sta sempre al suo posto: il kernel resta sempre in memoria.
- Decide chi può fare che cosa: stabilisce quando un processo (un programma in esecuzione) può usare il processore o la RAM.
- È l'unico che può toccare le macchine vere: il kernel è l'unico a comandare l'hardware.
- Tutti gli altri gli chiedono i servizi: le parti del SO che usi tu, come le impostazioni, chiedono al kernel di fare le cose per conto tuo.

L'analogia vale per i ruoli, ma non per il modo di lavorare: il capo reparto ragiona, il kernel esegue soltanto regole scritte da persone.

### Cosa fa davvero il kernel?

Il kernel ha quattro lavori principali:

1. **Gestisce la memoria:** decide quanta RAM può usare ogni processo e quando. Se un programma chiede più memoria di quella libera, il kernel sceglie quali dati tenere in RAM e quali spostare sul disco. Più avanti, nella sezione sulla memoria, vedrai che questo trucco si chiama memoria virtuale.

2. **Gestisce il processore:** decide quale processo usa il processore e per quanto tempo. La parte del kernel che sceglie i turni si chiama scheduler: lo studiamo più avanti in questa dispensa. Il suo scopo è far girare tutti i processi in modo equo e veloce.

3. **Gestisce i dispositivi tramite i driver:** quando un programma vuole scrivere su un file o mostrare qualcosa sullo schermo, non può farlo direttamente. Deve chiedere al kernel, e il kernel chiama il driver giusto per quel dispositivo. Il **driver** è un piccolo programma che sa parlare con un dispositivo preciso (lo vedremo meglio fra poco). Il kernel è come il centralino di un'azienda: riceve le richieste e le passa alla persona giusta.

4. **Protegge i dati:** il kernel impedisce a un programma di rovinare i dati di un altro. Se un programma prova a usare memoria che non è sua, il kernel lo ferma.

⚠️ **Errore comune.** «Kernel» e «sistema operativo» non sono sinonimi: il kernel è soltanto un pezzo del SO.

Il sistema operativo completo è formato da più parti che lavorano insieme:
- il **kernel**, che comanda l'hardware;
- lo **scheduler**, che decide quale processo usa il processore;
- il **file system**, che organizza i file sul disco;
- i **driver**, cioè le istruzioni per parlare con ogni dispositivo;
- l'**interfaccia**, cioè le parti che vedi e tocchi tu, come le impostazioni.

<details>
<summary>🃏 <b>Un programma può comandare direttamente il disco?</b></summary>
Di norma no: chiede al sistema operativo, che è l'unico a comandare l'hardware.
</details>

✏️ **Disegna (2 min).** Disegna i quattro livelli della tabella per il tuo telefono. Scrivi il nome del suo sistema operativo e di due programmi che usi.
<details>
<summary>🃏 <b>Soluzione</b></summary>
Dall'alto in basso: tu (utente); due programmi, per esempio WhatsApp e il browser; il sistema operativo, per esempio Android o iOS; l'hardware del telefono (processore, RAM, memoria, schermo, microfono). Controlla che le frecce vadano da un livello a quello vicino e che i programmi non siano collegati direttamente all'hardware.
</details>

### 🔍 Nascondere i dettagli
#fatto👍 

Un programma che salva una foto non sa se il disco è di una marca o di un'altra. Dice al SO «salva questa foto» e il SO si occupa di tutti i dettagli. Quando un'operazione complicata viene nascosta dietro un comando semplice, si parla di **astrazione**. Succede anche quando guidi: premi l'acceleratore senza sapere come funziona il motore.

<details>
<summary>🃏 <b>Che cos'è l'astrazione?</b></summary>
Nascondere i dettagli complicati dietro un'operazione semplice, come «salva» che funziona su qualunque disco.
</details>

## ⏱️ Il processore: chi lavora adesso

### ✅ Processi e scheduler
#fatto👍 

Un **programma** è un file che contiene delle istruzioni e sta fermo sul disco. È come una ricetta scritta nel libro: finché resta nel libro, nessuno cucina. Un **processo** è un programma **in esecuzione**: è la ricetta che stai cucinando in questo momento. L'analogia vale così: lo stesso programma può diventare più processi, come la stessa ricetta può essere cucinata due volte. Il telefono ha decine o centinaia di processi attivi.

Un **core** è un'unità di calcolo del processore: esegue le istruzioni di un solo processo alla volta. Un telefono recente ha di solito 8 core e da 6 a 12 GB di RAM (valori tipici e approssimati: il tuo può essere diverso).

🧪 **Prevedi prima di leggere.** Il telefono ha molti più processi che core, eppure musica, messaggi e mappa sembrano andare insieme. Come è possibile? Scrivi un'ipotesi in una riga, poi continua.

Il pezzo del SO che decide **quale processo usa un core e per quanto tempo** si chiama **scheduler**. Il tempo concesso a ogni turno si chiama **quanto di tempo**. Nei sistemi reali dura pochi millisecondi e dipende dal sistema. Un millisecondo è un millesimo di secondo. Vediamo un esempio con un core solo e tre processi (i numeri sono inventati per l'esempio). Lo scheduler dà il core a ogni processo per 10 ms, poi passa al successivo:

| Da 0 a 10 ms | Da 10 a 20 ms | Da 20 a 30 ms | Da 30 a 40 ms | Da 40 a 50 ms |
| --- | --- | --- | --- | --- |
| Musica | Messaggi | Mappa | Musica | Messaggi |

*Didascalia: i processi si alternano così in fretta che sembrano andare insieme.*

È come la fila alla cassa: ogni cliente aspetta il suo turno e la cassiera serve una persona alla volta. Ma c'è una differenza importante. La cassiera finisce un cliente e poi passa al successivo; lo scheduler invece **interrompe** un processo a metà e lo riprende più tardi, finché ha finito. Con 8 core, otto processi possono andare davvero nello stesso istante; gli altri aspettano il proprio turno.

<details>
<summary>🃏 <b>Che differenza c'è fra programma e processo?</b></summary>
Il programma è il file fermo sul disco; il processo è il programma in esecuzione.
</details>
<details>
<summary>🃏 <b>Che cosa decide lo scheduler?</b></summary>
Quale processo usa un core e per quanto tempo.
</details>
<details>
<summary>🃏 <b>Che cos'è il quanto di tempo?</b></summary>
Il tempo che un processo può usare un core prima di cedere il turno.
</details>

✏️ **Spiega a voce (1 min).** Perché non vediamo mai i turni dei processi? Spiegalo a un compagno usando il quanto di tempo.
<details>
<summary>🃏 <b>Soluzione</b></summary>
Il quanto di tempo dura pochi millisecondi, e i nostri occhi e le nostre orecchie non si accorgono di cambiamenti così rapidi. Lo scheduler passa il core da un processo all'altro tantissime volte al secondo, quindi ogni processo sembra lavorare senza interruzioni. Controlla di aver usato le parole «quanto di tempo» e «scheduler».
</details>

### 🔍 Perché i processi vanno a turni
#fatto👍 

Il SO potrebbe far finire un processo e poi passare al successivo. Non lo fa per due motivi.

1. **Un processo spesso aspetta.** Per esempio, un programma che attende un tuo tocco non calcola nulla. Se il SO tenesse il core fermo su quel processo, sprecherebbe tempo, come l'operatore degli anni Cinquanta che aspettava le persone. Con i turni, il core passa subito a un altro processo.
2. **Un processo può bloccarsi.** Se un programma sbaglia e ripete lo stesso lavoro all'infinito, senza i turni terrebbe occupato il core per sempre e il telefono si fermerebbe.

Con i turni il SO resta al comando. Se un programma non risponde, il SO può fermarlo e liberare le risorse che usava.

### 🔍 Un processo bloccato
#fatto👍 

Quando un'app non risponde puoi chiuderla in modo forzato: su Windows con **Termina attività**, su Android con **Forza arresto** (le voci cambiano da telefono a telefono). Il resto del sistema continua a funzionare perché lo scheduler non ha mai lasciato quel processo al comando di tutta la macchina: gli ha dato soltanto dei turni, e tra un turno e l'altro il SO può intervenire.

<details>
<summary>🃏 <b>Perché lo scheduler non lascia un processo andare finché vuole?</b></summary>
Perché potrebbe aspettare senza fare nulla o bloccarsi, e terrebbe fermi tutti gli altri.
</details>

## 🧮 La memoria

### ✅ Un'area per ogni processo


La **RAM** è la memoria veloce e temporanea dove stanno i programmi in esecuzione e i loro dati: quando spegni il computer, si svuota. Il SO divide la RAM in **aree**. Assegna un'area a ogni processo e la riprende quando il processo finisce.

**Il problema.** Se due programmi scrivessero nella stessa zona di RAM, uno cancellerebbe i dati dell'altro. Per evitarlo, il SO dà a ogni processo una sua area e il processo lavora solo lì dentro.

🛠️ **Dove vederlo.** Su Windows premi `Ctrl+Maiusc+Esc` (Gestione attività): trovi processi, uso del processore e della memoria. Sul telefono cerca nelle impostazioni la voce sulla memoria (cambia da modello a modello).

<details>
<summary>🃏 <b>Come divide la RAM il sistema operativo?</b></summary>
Assegna un'area a ogni processo e la riprende quando il processo finisce.
</details>

### 🔍 Protezione e RAM piena

**Protezione.** Un processo non può leggere né scrivere nell'area di un altro processo. Se ci prova, il SO lo ferma. Per questo un gioco che si blocca non cancella le tue foto.

**RAM piena.** Quando la RAM non ha più spazio libero, il SO deve scegliere che cosa fare. Su un telefono può chiudere le app che stanno in secondo piano. Su un computer può spostare i dati poco usati sul disco, che però è più lento della RAM. È uno dei motivi per cui un PC con troppe schede aperte rallenta.

<details>
<summary>🃏 <b>Che cosa succede se un processo tocca la memoria di un altro?</b></summary>
Il sistema operativo lo ferma: la protezione impedisce che un processo rovini i dati di un altro.
</details>
<details>
<summary>🃏 <b>Che cosa può fare il sistema operativo quando la RAM è piena?</b></summary>
Chiudere app in secondo piano o spostare dati sul disco, che è più lento.
</details>

### 🤓 Una bugia ben organizzata

Ogni processo vede una memoria tutta sua, con indirizzi che partono da zero, come se nel computer ci fosse soltanto lui. Non è vero. Dietro le quinte, il SO traduce gli indirizzi che il processo crede di usare in zone reali della RAM. Questo trucco si chiama **memoria virtuale**. Funziona perché il SO fa tutta la traduzione da solo e il programma non se ne accorge.

**Come funziona:**
- Il SO dà a ogni programma l'illusione di avere tutta la memoria per sé, con indirizzi che partono da zero.
- Quando la RAM è piena, il SO sposta temporaneamente alcuni dati sul disco (che è più lento) per fare spazio nella RAM.
- Quando quei dati servono di nuovo, il SO li riporta in RAM. È come avere una RAM in più nascosta sul disco.

**A che cosa serve:**
- Permette di tenere aperti molti programmi insieme anche se la RAM non basterebbe per tutti.
- Tiene separati i programmi: un errore in uno non blocca gli altri.

**Il programma si accorge di questo trucco?**
- No. Il programma non sa che esiste la memoria virtuale. Per lui sembra di avere una RAM enorme e velocissima.
- Il programma usa indirizzi «virtuali» (che partono da zero) e il SO li trasforma in indirizzi reali della RAM o, se serve, in posizioni sul disco.
- Il programma non può scegliere che cosa mettere sul disco: decide sempre il SO.

**Come funziona su Windows:**
- Windows usa un file chiamato `pagefile.sys` come spazio di memoria virtuale sul disco. Il file è nascosto e di solito si trova in `C:\pagefile.sys`.
- Di norma Windows ne gestisce da solo le dimensioni.
- Puoi vedere le dimensioni e modificarle: tasto destro su «Questo PC», poi «Proprietà», «Impostazioni di sistema avanzate», «Prestazioni», «Avanzate», «Modifica» sotto «Memoria virtuale».
- Se disabiliti il file di paging, Windows ne crea uno automatico di dimensioni minime per motivi di stabilità, ma le prestazioni possono peggiorare quando la RAM è piena.
- I programmi non vedono il file di paging: nessun software può scriverci o leggerci direttamente, e se ne occupa il SO.

## 📁 File e periferiche

### ✅ File system: dove finisce ogni dato
#fatto👍 

Un disco è una lunga fila di byte senza nomi. Il SO aggiunge un **file system**, che fa tre cose: dà un nome a ogni file, lo mette in una cartella e ricorda in quale posizione del disco sta. Quando apri `C:/Foto/vacanza.jpg`, il file system dice al SO dove andare a prendere quei byte.

🔧 **In laboratorio** lavoriamo con file e cartelle sul PC: è il file system al lavoro.

<details>
<summary>🃏 <b>A che cosa serve il file system?</b></summary>
A dare nomi ai file, organizzarli in cartelle e ricordare dove stanno sul disco.
</details>

### ✅ Driver: il traduttore
#fatto👍 

Ogni dispositivo ha il suo linguaggio: una stampante e una tastiera non si comandano allo stesso modo. Il **driver** è un piccolo programma che traduce gli ordini del SO nel linguaggio di un dispositivo preciso. Esempio: colleghi una stampante nuova. Senza il suo driver, il SO non sa come darle gli ordini. Per questo la parola «traduttore» nel titolo: il driver traduce fra il SO e il dispositivo.

<details>
<summary>🃏 <b>Che cos'è un driver?</b></summary>
Un piccolo programma che traduce fra il sistema operativo e un dispositivo, come una stampante.
</details>

## 🧱 Kernel e interfaccia

### ✅ Il kernel

Il **kernel** è il **nucleo** del sistema operativo: comanda direttamente l'hardware e resta sempre in memoria. Il SO completo è più grande: comprende il kernel, lo scheduler, il file system, i driver e le parti che usi tu, come le impostazioni.

⚠️ **Errore comune.** «Kernel» e «sistema operativo» non sono sinonimi: il kernel è soltanto un pezzo del SO.

### ✅ L'interfaccia utente (o GUI)
#fatto👍 

GUI = Graphical User Interface

L'**interfaccia utente** è la parte del SO che vedi e tocchi: lo schermo, le icone, i menu. Può essere anche un terminale, dove scrivi dei comandi con la tastiera. Cambia l'aspetto, ma il lavoro che il SO fa sotto resta lo stesso.

<details>
<summary>🃏 <b>Che cos'è il kernel?</b></summary>
Il nucleo del sistema operativo: sta sempre in memoria e parla direttamente con l'hardware.
</details>
<details>
<summary>🃏 <b>Kernel e sistema operativo sono la stessa cosa?</b></summary>
No: il kernel è il nucleo; il sistema operativo comprende anche file system, driver e interfaccia.
</details>

### 🔍 La chiamata di sistema

**O system call**

Un programma che vuole aprire una foto non va a leggere il disco da solo. Segue questi passi:

1. Il programma **chiede** al kernel di aprire il file. Questa richiesta si chiama **chiamata di sistema**.
2. Il kernel controlla che il programma abbia il permesso di aprire quel file.
3. Il kernel passa la richiesta al driver del disco.
4. Il driver legge i dati dal disco.
5. I dati tornano al programma.

Perché tanti passaggi? Per due motivi. **Protezione:** il kernel può rifiutare le richieste che non sono permesse, per esempio un gioco non può leggere le tue password. **Semplicità:** chi scrive il programma deve solo chiedere «apri questo file»; non deve conoscere ogni modello di disco.

### 🔍 I permessi delle app

Quando un'app ti chiede «Consenti l'accesso al microfono?», il SO sta mettendo un cancello davanti al microfono: l'app può usarlo solo se tu rispondi di sì. È una protezione utile, perché una torcia non ha bisogno dei tuoi contatti. Ma c'è anche l'altra faccia. Il SO vede tutto ciò che passa da lui, e chi lo scrive decide dove mettere i cancelli e quali regole seguire. Quindi devi fidarti di chi ha scritto il SO.

💭 Il SO ti protegge dalle app, ma chi protegge te dal SO? Non c'è una risposta sola: prova a darne una, con un esempio.
<details>
<summary>🃏 <b>Soluzione</b></summary>
Risposta possibile: ci protegge la legge (per esempio le norme sulla privacy), che obbliga le aziende a dichiarare quali dati raccolgono. Ci proteggono anche i controlli di esperti indipendenti e la possibilità di scegliere sistemi aperti come Linux, il cui codice può essere letto da tutti. Va bene qualsiasi risposta che porti un esempio concreto.
</details>

<details>
<summary>🃏 <b>Che cos'è una chiamata di sistema?</b></summary>
La richiesta con cui un programma chiede al kernel di fare qualcosa al suo posto, come aprire un file.
</details>
<details>
<summary>🃏 <b>Perché un'app chiede il permesso per il microfono?</b></summary>
Perché è il sistema operativo a decidere che cosa può fare un'app; così protegge i tuoi dati.
</details>

## 📜 Dal turno dell'operatore ad Android

### 🤓 Operatore e time-sharing
#saltato

Nei primi anni Sessanta nascono i primi sistemi a **divisione di tempo** (*time-sharing*). Molte persone, ciascuna davanti al proprio terminale, usavano la stessa macchina a turni così rapidi che ognuna credeva di averla tutta per sé. È la stessa idea dello scheduler di oggi, applicata alle persone invece che ai processi.

### 🤓 Linux dentro Android
#fatto👍 

Nel 1991 uno studente finlandese, Linus Torvalds, pubblicò le prime versioni di un kernel nuovo, poi chiamato **Linux**. Oggi lo usano molti server e anche Android. Quindi due sistemi con aspetto diversissimo possono avere lo stesso kernel sotto. Per questo ricorda: il kernel non è il sistema operativo.

## ✏️ Metti alla prova

1. **Chi lo fa? (✅, 3 min).** Per ognuna delle quattro situazioni scrivi quale parte del SO fa il lavoro: il processore, la memoria, il file system o i driver.
   - Colleghi un mouse nuovo e funziona subito.
   - Trovi un documento cercandolo per nome in una cartella.
   - Mentre scarichi un file puoi continuare a scrivere.
   - Un'app va in crash e le altre non perdono i loro dati.
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Mouse nuovo: i driver, perché traducono fra il SO e il dispositivo. Documento cercato per nome: il file system, perché ricorda nome, cartella e posizione di ogni file. Scaricare e scrivere insieme: il processore, perché lo scheduler alterna i processi. App in crash: la memoria, perché ogni processo ha la sua area e il SO impedisce che i dati si mescolino.
   </details>
2. **Scheduler a mano (✅, 5 min).** Un core, quanto di tempo 10 ms. Il processo A ha bisogno di 20 ms di calcolo, B di 10 ms, C di 30 ms. I turni vanno nell'ordine A, B, C, poi si ricomincia da A, saltando chi ha già finito. Scrivi in una tabella chi usa il core in ogni intervallo di 10 ms. Quanti intervalli servono? Quale processo finisce per primo?
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Intervalli: 0-10 A, 10-20 B, 20-30 C, 30-40 A, 40-50 C, 50-60 C. A ha usato 20 ms in totale e finisce a 40 ms. B ha bisogno di 10 ms, li usa nel primo turno e finisce per primo, a 20 ms. C ha bisogno di 30 ms, quindi finisce per ultimo, a 60 ms. Servono 6 intervalli (60 ms = 20 + 10 + 30).
   </details>
3. **Riordina (✅, 2 min).** Metti in ordine i passi con cui un programma legge una foto dal disco:
   - A. Il driver legge i dati dal disco.
   - B. Il programma chiede al kernel di aprire la foto.
   - C. I dati tornano al programma.
   - D. Il kernel passa la richiesta al driver del disco.
   - E. Il kernel controlla che il programma abbia il permesso.
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Ordine: B, E, D, A, C. Prima il programma fa la richiesta (B); poi il kernel controlla il permesso (E), perché non deve mai usare il disco per un programma non autorizzato; poi passa la richiesta al driver (D); il driver legge i dati (A); infine i dati tornano al programma (C).
   </details>
4. **Un'app non risponde (🔍, 3 min).** Un gioco si blocca, ma il resto del telefono funziona e riesci a chiuderlo. Spiega in tre frasi perché non si è bloccato tutto. Usa le parole *scheduler* e *turno*.
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Possibile svolgimento: lo scheduler dà a ogni processo soltanto un turno breve sul core. Quando il turno del gioco finisce, lo scheduler lo interrompe e passa il core agli altri processi, anche se il gioco è bloccato. Perciò il SO resta al comando e può chiudere il gioco, mentre il resto del telefono continua a funzionare.
   </details>
5. **La torcia curiosa (🔍, 3 min).** Un'app torcia chiede il permesso di leggere i tuoi contatti. Che cosa dovrebbe fare il SO prima di dare il permesso? Che cosa puoi fare tu?
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   Il SO dovrebbe mostrarti una richiesta chiara e dare il permesso solo se tu rispondi di sì. Tu puoi rifiutare: una torcia non ha bisogno dei contatti, quindi la richiesta è sospetta. Puoi anche togliere il permesso dalle impostazioni o disinstallare l'app.
   </details>
6. **Guarda il SO al lavoro (🛠️, facoltativo, 5 min).** Su un computer Windows apri Gestione attività con `Ctrl+Maiusc+Esc`. Quanti processi vedi? Quale usa più memoria? Non toccare nulla.
   <details>
   <summary>🃏 <b>Soluzione</b></summary>
   I numeri cambiano da computer a computer: di solito vedi da alcune decine a oltre cento processi. Per trovare quello che usa più memoria, clicca sull'intestazione della colonna «Memoria». Controlla di aver scritto un numero e il nome di un processo.
   </details>

**🚪 Uscita.** Rispondi in una frase: se due programmi vogliono usare il processore nello stesso istante, chi decide e con quale regola?
<details>
<summary>🃏 <b>Soluzione</b></summary>
Decide lo scheduler, che è una parte del SO. La regola: dà a ogni processo un turno (il quanto di tempo) e poi passa il core al processo successivo.
</details>

## 🔗 Dove andiamo

Nella [S1 di settembre-ottobre](../1%20SETT-OTT/%28STU%29%201CI%20sett-ott%20S1%20-%20Informatica%20e%20computer.md) hai visto hardware e software. Qui il SO fa da ponte fra i due. Nella prossima dispensa vediamo **come si sveglia il computer**: che cosa succede fra il pulsante di accensione e la schermata di blocco. Nelle ultime settimane scendiamo ancora più in basso, fino agli interruttori che stanno sotto il SO e lo fanno funzionare.

## 📚 Fonti e risorse

- [Sistema operativo (Wikipedia)](https://it.wikipedia.org/wiki/Sistema_operativo): definizione e componenti. Leggi solo l'inizio.
- [Scheduler (Wikipedia)](https://it.wikipedia.org/wiki/Scheduler): per approfondire come si sceglie quale processo va avanti. Guarda solo la prima parte.
- [Linux kernel (Wikipedia, in inglese)](https://en.wikipedia.org/wiki/Linux_kernel): la storia del kernel. Guarda la prima versione del 1991 nella scheda a destra.
- **Crediti immagine:** «Operating system placement», di Golftheman, licenza [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), da [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Operating_system_placement.svg).

---

🏠 [Indice](../README.md) · [S2 - Il boot](%28STU%29%201CI%20nov-dic%20S2%20-%20Il%20boot.md) ➡️

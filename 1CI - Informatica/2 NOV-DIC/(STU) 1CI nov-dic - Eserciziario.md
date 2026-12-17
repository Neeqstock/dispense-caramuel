⬅️ [S6 - Ripasso attivo](%28STU%29%201CI%20nov-dic%20S6%20-%20Ripasso%20attivo.md)

# 🏋️ Eserciziario · 1CI nov-dic

**1CI · Novembre-Dicembre · Eserciziario di ripasso**

⏱️ **Tempo: ✅ circa 50 minuti · 🔍 circa 35 minuti in più** · nessun compito a casa obbligatorio.

>**Legenda:** 📜 caso reale · 🟢 svolto: prova prima, poi apri la tendina · 🎯 da provare: prova da solo, poi controlla · ✅ base · 🔍 più impegnativo · 📖 teoria · ✏️ pratica scritta · 📌 controllo · ⚠️ errore comune · 🧠 da ricordare · 🃏 soluzione

Ogni parte nasce da un caso: una scena, un problema da risolvere. Prima guarda il 📜, prova a rispondere alla consegna del 🟢, poi apri la tendina e controlla i passaggi. Infine prova i 🎯 da solo.

| Parte | Argomento | Livello | Esercizi |
|---|---|:-:|---:|
| 1 | Sistema operativo: processore, memoria, kernel | ✅ 🔍 | 8 |
| 2 | Boot: dalla staffetta di avvio al loop | ✅ 🔍 | 6 |
| 3 | Relè e porte: NOT, AND, OR | ✅ 🔍 | 6 |
| 4 | NAND: un mattone per tutto | ✅ 🔍 | 4 |
| 5 | Somma binaria: XOR, AND e riporto | ✅ 🔍 | 5 |
| 6 | Progettare circuiti con porte logiche | ✅ 🔍 | 5 |

---

## Parte 1 · Il regista: sistema operativo ✅ 🔍

### 📜 1202 sulla Luna

Luglio 1969, discesa dell'Apollo 11. Il computer di bordo inizia a segnalare allarmi con codici 1201 e 1202: troppi compiti da svolgere nello stesso momento. Il software, scritto al MIT sotto la guida di Margaret Hamilton, non si blocca: scarta i compiti meno importanti e tiene quelli necessari all'atterraggio. Il problema, in parole semplici: **più lavori che tempo**. Chi decide che cosa passa per primo?

### 🟢 1.1 · Chi lavora: sistema operativo o app? ✅

**Consegna.** Per ogni voce scrivi **SO** (sistema operativo) o **App** (programma per l'utente):
a) decidere quale programma usa il processore; 
b) correggere l'ortografia di un documento; 
c) dare a due programmi spazi di memoria separati;
d) far parlare la tastiera con il programma che scrivi.

<details>
<summary>🃏 <b>1.1 — Svolgimento</b></summary>

**Passaggi.**
1. Chiediti: la voce parla di una **risorsa condivisa** (processore, memoria, periferiche) o di un **compito dell'utente**?
2. Risorsa condivisa → SO. Compito dell'utente → App.

Risposte: a) SO · b) App · c) SO · d) SO (il driver della tastiera è di base).

📌 **Controllo:** se un programma non può decidere da solo, lo fa il SO.
⚠️ **Errore comune:** «Word è il sistema operativo». Word è un'app: usa il SO per usare il processore.
🧠 <u>Il sistema operativo gestisce le risorse; le app le chiedono a lui.</u>
</details>

### 🟢 1.2 · Quattro turni per tre processi 🔍

**Consegna.** Tre processi arrivano tutti a `t = 0`, nell'ordine A, B, C. Il lavoro necessario è **A = 5 ms**, **B = 3 ms**, **C = 2 ms** (dati inventati). Il processore dà a ciascuno un turno di al massimo **2 ms** (quanto), poi passa al successivo in coda. Scrivi i turni e l'istante in cui finisce ogni processo.

<details>
<summary>🃏 <b>1.2 — Svolgimento</b></summary>

**Passaggi.**
1. Coda iniziale: A, B, C.
2. A usa 2 ms (resta 3). Coda: B, C, A.
3. B usa 2 ms (resta 1). Coda: C, A, B.
4. C usa 2 ms: **finisce a 6 ms**. Coda: A, B.
5. A usa 2 ms (resta 1). Coda: B, A.
6. B usa 1 ms: **finisce a 9 ms**. Coda: A.
7. A usa 1 ms: **finisce a 10 ms**.

Turni: A 0–2 · B 2–4 · C 4–6 · A 6–8 · B 8–9 · A 9–10.

📌 **Controllo:** 5 + 3 + 2 = 10 ms, e l'ultimo istante è 10.
⚠️ **Errore comune:** dare per finito un processo solo perché ha avuto un turno. Se gli restano ms, torna in coda.
🧠 <u>Il round robin non sceglie per importanza: fa il giro.</u> A Hamilton servivano le priorità, come nel 1202.
</details>

### 🎯 1.3 · Il processore è occupato ✅ ✏️

**Consegna (modello semplificato).** Il processore è molto occupato. In questo esempio il navigatore ha priorità alta, la musica media e le notifiche di un gioco bassa. Quale processo dovrebbe ricevere più tempo di processore? Lo scheduler cancella per forza gli altri due? Spiega il ragionamento in due frasi.

<details>
<summary>🃏 <b>1.3 — Soluzione</b></summary>

Il navigatore dovrebbe ricevere più tempo di processore, perché ha priorità alta. Lo scheduler assegna i turni: non cancella per forza musica e notifiche; anche quei processi possono ricevere tempo, secondo le regole del sistema.

</details>

### 🎯 1.4 · Kernel o sistema operativo? ✅ 📖

**Consegna.** In una frase, spiega la differenza fra **kernel** e **sistema operativo**.

<details>
<summary>🃏 <b>1.4 — Soluzione</b></summary>

Il kernel è il nucleo che parla direttamente con l'hardware; il sistema operativo è l'insieme: kernel, servizi, interfaccia e programmi di base.

</details>

### 🎯 1.5 · RAM e disco dopo lo spegnimento ✅ ✏️

**Consegna.** Il PC si spegne all'improvviso. Scrivi che cosa si **perde** e che cosa **resta**: un documento non salvato; una foto salvata sul disco.

<details>
<summary>🃏 <b>1.5 — Soluzione</b></summary>

Si perde il documento non salvato, che stava nella RAM. Resta la foto, che sta sul disco.

</details>

### 🎯 1.6 · Perché l'app non tocca il disco da sola? 🔍 ✏️

**Consegna.** Un'app vuole leggere un file. Perché non parla direttamente con il disco? Scrivi due motivi, con una frase ciascuno.

<details>
<summary>🃏 <b>1.6 — Soluzione</b></summary>

1. Protezione: il SO controlla i permessi, così un programma non rovina i dati di un altro.
2. Semplicità: il SO nasconde i dettagli del disco e offre un servizio uguale per tutti.

</details>

### 🎯 1.7 · Tre app, un solo core ✅ ✏️

**Consegna (scenario inventato).** Un telefono ha un solo core disponibile in questo momento. Stanno funzionando il navigatore, la musica e un'app di messaggi. Sembrano andare avanti insieme. Spiega in due frasi che cosa fa lo **scheduler** e se il core esegue davvero tutti e tre i processi nello stesso istante.

<details>
<summary>🃏 <b>1.7 — Soluzione</b></summary>
Lo scheduler assegna al navigatore, alla musica e all'app di messaggi turni brevi sul core. Il core esegue un processo alla volta, ma passa così rapidamente da un processo all'altro che a noi sembra che lavorino insieme.
</details>

### 🎯 1.8 · Un'app si blocca, il telefono no ✅ ✏️

**Consegna (scenario inventato).** Un gioco smette di rispondere, ma la musica continua e puoi abbassare il volume. Il telefono intero si è fermato? Indica quale componente può continuare a gestire gli altri processi e spiega che cosa suggeriscono questi indizi.

<details>
<summary>🃏 <b>1.8 — Soluzione</b></summary>
Probabilmente si è bloccato il processo del gioco, non tutto il telefono. Il sistema operativo e il suo kernel continuano a gestire gli altri processi, come la musica e il controllo del volume; il solo blocco del gioco non dimostra che si sia fermato l'intero computer.
</details>

---

## Parte 2 · La staffetta: il boot ✅ 🔍

### 📜 Un aggiornamento e un riavvio infinito (2024)

Il 19 luglio 2024 un aggiornamento di un software di sicurezza (CrowdStrike Falcon) ha mandato in errore milioni di computer Windows. Il componente aggiornato lavorava a stretto contatto con il **kernel**, il nucleo del sistema operativo. Molti PC mostravano una schermata di errore prima di arrivare all'accesso. Il caso fa vedere perché un problema in una parte che lavora vicino al kernel può impedire l'avvio normale.

### 🟢 2.1 · Riordina la staffetta ✅

**Consegna.** Metti in ordine: schermata di accesso · kernel · firmware · bootloader · servizi.

<details>
<summary>🃏 <b>2.1 — Svolgimento</b></summary>

**Passaggi.**
1. Chi parte per primo, all'accensione? Un programma fisso nella scheda: il **firmware**.
2. Il firmware cerca un programma di avvio: il **bootloader**.
3. Il bootloader carica il **kernel**.
4. Il kernel avvia i **servizi**.
5. Solo alla fine compare la **schermata di accesso**.

Ordine: firmware → bootloader → kernel → servizi → schermata di accesso.

📌 **Controllo:** il kernel parte prima dei servizi, e lo schermo è l'ultimo gradino.
⚠️ **Errore comune:** «il kernel si carica da solo». Lo carica il bootloader.
🧠 <u>Ogni gradino prepara il successivo.</u>
</details>

### 🟢 2.2 · Dove si ferma il PC? 🔍

**Consegna.** Il firmware parte, poi il bootloader parte, ma il kernel non si carica e compare un messaggio di errore. A quale passo ci si è fermati? Perché la schermata di accesso non compare?

<details>
<summary>🃏 <b>2.2 — Svolgimento</b></summary>

**Passaggi.**
1. Individua l'ultimo passo riuscito: il bootloader.
2. Il passo che fallisce è il caricamento del kernel.
3. Servizi e schermata vengono dopo: se il kernel non parte, non partono nemmeno loro.

Risposta: ci si ferma al caricamento del kernel; la schermata non compare perché viene per ultima.

📌 **Controllo:** se un passo fallisce, tutti quelli dopo non partono.
⚠️ **Errore comune:** «non compare lo schermo, quindi il problema è lo schermo». Lo schermo è l'ultimo gradino, non il primo.
🧠 <u>Un guasto nel boot si cerca dal passo che manca, non dall'ultimo che si vede.</u>
</details>

### 🎯 2.3 · Che cosa fa il firmware? ✅ 📖

**Consegna.** In una frase, dì che cosa fa il firmware all'accensione.

<details>
<summary>🃏 <b>2.3 — Soluzione</b></summary>

È un programma fisso, nella scheda madre, che controlla l'hardware e cerca il programma di avvio (bootloader).

</details>

### 🎯 2.4 · Il riavvio che non finisce mai 🔍 ✏️

**Consegna.** Un PC supera il controllo iniziale e mostra il menu del bootloader. Dopo che scegli un sistema, compare un errore mentre il computer prova a caricare il kernel; il problema si ripete a ogni avvio. Quale passaggio della staffetta è il primo che sospetti? Quali due passaggi sai che sono già riusciti? Spiega il tuo ragionamento in due frasi.

<details>
<summary>🃏 <b>2.4 — Soluzione</b></summary>

Il primo passaggio sospetto è il caricamento del kernel dal bootloader: potrebbe mancare il file o esserci un problema nel sistema scelto. Il firmware e il bootloader sono già partiti, perché il computer ha completato il controllo iniziale e ha mostrato il menu; non è un'app aperta manualmente dopo l'accesso.

</details>

### 🎯 2.5 · «Nessun dispositivo di avvio» 🔍 ✏️

**Consegna (scenario inventato).** All'accensione compare il messaggio «Nessun dispositivo di avvio». Il PC riesce a mostrare anche le impostazioni UEFI. Quale programma ha sicuramente iniziato a funzionare? Quale passaggio non è riuscito? Che cosa puoi dire sul kernel: è partito oppure no?

<details>
<summary>🃏 <b>2.5 — Soluzione</b></summary>
Il firmware UEFI è partito: lo dimostra la schermata delle sue impostazioni. Il firmware non ha trovato o avviato un bootloader valido sul disco. Il kernel non è ancora partito, perché è il bootloader a cercarlo e a caricarlo in RAM.
</details>

### 🎯 2.6 · Perché il sistema operativo non parte per primo? ✅ 📖

**Consegna.** Un compagno dice: «Quando accendo il PC, la CPU potrebbe partire direttamente dal sistema operativo sul disco». Spiega perché il modello studiato usa prima il **firmware**. Nella risposta usa le parole *RAM* e *memoria non volatile*.

<details>
<summary>🃏 <b>2.6 — Soluzione</b></summary>
All'accensione la RAM non contiene ancora il sistema operativo, mentre il firmware è già scritto in una memoria non volatile sulla scheda madre. Il processore può iniziare da quel programma; il firmware avvia il bootloader, che trova il kernel sul disco e lo carica in RAM.
</details>

---

## Parte 3 · Un interruttore che decide: relè e porte ✅ 🔍

### 📜 Una falena nel relè (1947)

Il 9 settembre 1947, nel registro di un calcolatore Mark II di Harvard, fatto di relè (interruttori comandati elettricamente), fu incollata una **falena** trovata dentro un relè, con la nota *«First actual case of bug being found»*. Il termine *bug* esisteva già: questa pagina contribuì a renderlo famoso nel mondo dei computer. Il relè è un componente fisico; la porta logica è la funzione che il circuito realizza.

### 🟢 3.1 · Serie e parallelo ✅

**Consegna.** Due interruttori A e B controllano una lampadina.
- Caso 1: interruttori **in serie** (uno dopo l'altro). La lampadina è accesa solo se sono chiusi **entrambi**.
- Caso 2: interruttori **in parallelo** (uno accanto all'altro). La lampadina è accesa se è chiuso **almeno uno**.

Quale porta realizza ciascun caso? Scrivi la tabella a mano.

<details>
<summary>🃏 <b>3.1 — Svolgimento</b></summary>

**Passaggi.**
1. Scrivi le quattro righe in ordine: 00, 01, 10, 11.
2. Serie: accesa solo in 11 → **AND**.
3. Parallelo: accesa in 01, 10 e 11 → **OR**.

| A | B | Serie (AND) | Parallelo (OR) |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |

📌 **Controllo:** l'AND ha un solo 1 in uscita; l'OR ne ha tre.
⚠️ **Errore comune:** scambiare serie e parallelo.
🧠 <u>Serie = tutti devono essere chiusi (AND). Parallelo = basta uno (OR).</u>
</details>

### 🟢 3.2 · L'allarme di casa 🔍

*Scenario verosimile e inventato.*

**Consegna.** Un allarme suona se **(la porta è aperta o la finestra è aperta) e** l'allarme è armato. Chiamiamo P (porta), F (finestra), R (armato). Scrivi la tabella delle 8 righe e segna quelle in cui l'allarme suona.

<details>
<summary>🃏 <b>3.2 — Svolgimento</b></summary>

**Passaggi.**
1. Tre ingressi: P, F, R. Le righe sono 2³ = 8.
2. Prima calcola la parentesi: P OR F.
3. Poi fai AND con R.
4. Riga per riga, controlla il risultato.

Righe in cui suona: P=0 F=1 R=1; P=1 F=0 R=1; P=1 F=1 R=1. In tutte e tre R = 1: con l'allarme spento non suona mai.

📌 **Controllo:** la riga 110 (porta aperta, finestra aperta, allarme spento) deve dare 0.
⚠️ **Errore comune:** pensare che con due aperture suoni meno. Con l'OR suona anche se sono aperte entrambe.
🧠 <u>Prima la parentesi, poi l'AND con il terzo ingresso.</u>
</details>

### 🎯 3.3 · Dal simbolo al nome ✅ 📖

**Consegna.** Scrivi il nome della porta per ciascun simbolo: ¬ · ∧ · ∨.

<details>
<summary>🃏 <b>3.3 — Soluzione</b></summary>

¬ = NOT (capovolge) · ∧ = AND (tutti e due) · ∨ = OR (almeno uno).

</details>

### 🎯 3.4 · Trova l'errore nella tabella dell'OR 🔍 ✏️

**Consegna.** Questa tabella dell'OR contiene un errore. Trovalo, correggilo e scrivi come lo hai visto.

| A | B | A OR B |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

<details>
<summary>🃏 <b>3.4 — Soluzione</b></summary>

L'ultima riga è sbagliata: con 1 OR 1 l'uscita è **1**. L'OR è vero anche quando entrambi gli ingressi sono veri; una tabella con 0 nell'ultima riga è di un'altra porta, che vedrai nella S5.

</details>

### 🎯 3.5 · Il Wi-Fi e la modalità aereo ✅ ✏️

**Consegna.** Il Wi-Fi è attivo se la modalità aereo **NON** è attiva. Scrivi la tabella delle due righe: modalità aereo spenta (0) e accesa (1). Quale porta è?

<details>
<summary>🃏 <b>3.5 — Soluzione</b></summary>

Spenta (0) → Wi-Fi attivo (1). Accesa (1) → Wi-Fi spento (0). È la porta **NOT**: inverte il valore.

</details>

### 🎯 3.6 · L'irrigazione dell'orto 🔍 ✏️

*Scenario verosimile e inventato.*

**Consegna.** Gli studenti di una scuola vogliono automatizzare l'irrigazione dell'orto. La pompa deve partire quando **il serbatoio non è vuoto e**, in più, **o il timer è attivo e il terreno è asciutto, oppure** qualcuno preme il pulsante manuale (per le prove). Sul quaderno:
1. Dai un nome a ogni condizione (V, A, T, M) e scrivi la frase con NOT, AND, OR, usando le parentesi.
2. **Disegna la rete logica**: un ingresso per ogni condizione, una porta per ogni parola, l'uscita «pompa» a destra.
3. Con la tua rete, dimmi se la pompa parte in queste situazioni: **a)** serbatoio pieno, timer attivo, terreno asciutto, pulsante non premuto; **b)** serbatoio vuoto, pulsante premuto; **c)** serbatoio pieno, timer attivo, terreno umido, pulsante non premuto.
4. Quante delle 16 righe della tabella danno pompa accesa? Contale ragionando, senza scriverle tutte.

<details>
<summary>🃏 <b>3.6 — Soluzione</b></summary>

1. V = serbatoio vuoto, A = terreno asciutto, T = timer attivo, M = pulsante manuale. Frase: `NOT V AND ((T AND A) OR M)`.
2. Una rete possibile:

```text
 T ──┐
     ├─[ AND ]──┐
 A ──┘          ├─[ OR ]──┐
 M ─────────────┘         ├─[ AND ]── pompa
 V ──[ NOT ]──────────────┘
```

3. **a)** sì: NOT V = 1, T AND A = 1, quindi la parentesi vale 1. **b)** no: V = 1, quindi NOT V = 0 e l'AND finale dà 0, anche con M = 1. **c)** no: T AND A = 0 e M = 0, quindi la parentesi vale 0.
4. **5 righe.** Serve V = 0 (8 righe). Con M = 1 la parentesi vale sempre 1: 4 righe. Con M = 0 serve T = 1 e A = 1: 1 riga. In tutto 4 + 1 = 5.

</details>

---

## Parte 4 · Un solo mattone: NAND ✅ 🔍

### 📜 Un solo tipo di porta

Il computer di bordo dell'Apollo, progettato al MIT, fu costruito con chip che realizzavano un solo tipo di porta: la **NOR** a tre ingressi. Con un solo tipo di mattone si costruiscono tutte le altre porte. La NAND, sorella della NOR, fa lo stesso lavoro: è il punto della parte. Il vantaggio è pratico: meno tipi di pezzi da fabbricare e controllare.

### 🟢 4.1 · La NAND e il NOT ✅

**Consegna.** Completa la tabella della NAND, poi costruisci un NOT con una sola NAND.

<details>
<summary>🃏 <b>4.1 — Svolgimento</b></summary>

**Passaggi.**
1. La NAND è un AND **capovolto**: prima calcola l'AND, poi inverti.
2. AND: vale 1 solo in 11. Capovolto: vale 0 solo in 11.
3. NOT: se colleghi i due ingressi della NAND insieme (entrambi A), ottieni NAND(A, A).

| A | B | A NAND B |
|:-:|:-:|:-:|
| 0 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

NOT: A = 0 → 1; A = 1 → 0. Ecco il NOT.

📌 **Controllo:** la NAND vale 0 solo quando tutti e due gli ingressi sono 1.
⚠️ **Errore comune:** NAND(0, 1) = 0 perché «c'è uno zero». No: 0 AND 1 = 0, capovolto è 1.
🧠 <u>Con gli ingressi uniti, la NAND diventa un NOT.</u>
</details>

### 🟢 4.2 · AND e OR con sole NAND 🔍

**Consegna.** Disegna un AND usando solo NAND: quante ti servono? Poi un OR: quante ti servono?

<details>
<summary>🃏 <b>4.2 — Svolgimento</b></summary>

**Passaggi.**
1. AND = NOT(NAND): la prima NAND calcola NAND(A, B); la seconda, con gli ingressi uniti, la capovolge. **2 NAND.**
2. OR: negare A e B con due NAND (ingressi uniti), poi combinarli con una NAND. **3 NAND**: NAND(NAND(A, A), NAND(B, B)).
3. Verifica l'OR con la tabella: 00 → 0, 01 → 1, 10 → 1, 11 → 1.

📌 **Controllo:** AND in 2 NAND, OR in 3 NAND.
⚠️ **Errore comune:** pensare che OR = NAND(A, B). È l'AND capovolto, non l'OR.
🧠 <u>Una porta non basta per avere tutte: serve combinarle.</u>
</details>

### 🎯 4.3 · Vero o falso: «NAND = NOT A AND NOT B» ✅ 📖

**Consegna.** Con A = 1 e B = 0 calcola il valore di NAND(A, B) e di NOT A AND NOT B. L'affermazione è vera o falsa?

<details>
<summary>🃏 <b>4.3 — Soluzione</b></summary>

NAND(1, 0) = 1. NOT A AND NOT B = 0 AND 1 = 0. I valori sono diversi: **falso**. La NAND nega il risultato dell'AND, non i singoli ingressi.

</details>

### 🎯 4.4 · Lo XOR con quattro NAND 🔍 ✏️

**Consegna.** Costruisci questo circuito con quattro NAND: t = NAND(A, B); X = NAND(NAND(A, t), NAND(B, t)). Compila la tabella per le quattro combinazioni di A e B. Quale porta hai costruito?

| A | B | X |
|:-:|:-:|:-:|
| 0 | 0 | ? |
| 0 | 1 | ? |
| 1 | 0 | ? |
| 1 | 1 | ? |

<details>
<summary>🃏 <b>4.4 — Soluzione</b></summary>

X vale 0, 1, 1, 0: è lo **XOR**, vero quando gli ingressi sono diversi. Lo hai costruito con sole NAND.

</details>

---

## Parte 5 · Un circuito che conta: somma binaria ✅ 🔍

### 📜 La macchina che sommava con gli ingranaggi

Nel Seicento, intorno al 1642, Blaise Pascal costruì una macchina meccanica che sommava con ingranaggi. Il punto difficile era il **riporto**: quando una cifra supera la base, bisogna passare la cifra successiva. Oggi lo stesso problema si risolve con due porte: lo XOR per la cifra di somma, l'AND per il riporto.

### 🟢 5.1 · Sommare due bit ✅

**Consegna.** Scrivi la somma **S** e il riporto **C** per tutte le coppie: 0+0, 0+1, 1+0, 1+1.

<details>
<summary>🃏 <b>5.1 — Svolgimento</b></summary>

**Passaggi.**
1. 0 + 0 = 0: S = 0, C = 0.
2. 0 + 1 = 1: S = 1, C = 0 (e lo stesso per 1 + 0).
3. 1 + 1 = 10 in binario: S = 0, C = 1.

| A | B | S | C |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

📌 **Controllo:** S è uno XOR di A e B; C è un AND.
⚠️ **Errore comune:** scrivere 1 + 1 = 2. In binario 2 non esiste: si scrive 10.
🧠 <u>In binario 1 + 1 = 10: somma 0, riporto 1.</u>
</details>

### 🟢 5.2 · Somma in colonna con i riporti 🔍

**Consegna.** Calcola 0110 + 0011 in colonna, da destra verso sinistra, segnando i riporti. Poi converti il risultato in decimale: che cosa ottieni?

<details>
<summary>🃏 <b>5.2 — Svolgimento</b></summary>

**Passaggi.**
1. Colonna più a destra: 0 + 1 = 1, riporto 0.
2. Colonna successiva: 1 + 1 = 10 → scrivi 0, riporto 1.
3. Colonna successiva: 1 + 0 + 1 (riporto) = 10 → scrivi 0, riporto 1.
4. Colonna successiva: 0 + 0 + 1 (riporto) = 1 → scrivi 1.

Risultato: **1001**. In decimale: 8 + 1 = **9**, cioè 6 + 3.

📌 **Controllo:** il risultato decimale deve essere 6 + 3 = 9.
⚠️ **Errore comune:** dimenticare il riporto nella terza colonna, o scrivere 2 invece di 10.
🧠 <u>Il riporto entra nella colonna successiva: non si perde.</u>
</details>

### 🎯 5.3 · Lo XOR in una frase ✅ 📖

**Consegna.** Scrivi la tabella dello XOR e, in una frase, quando la sua uscita vale 1.

<details>
<summary>🃏 <b>5.3 — Soluzione</b></summary>

Tabella: 00 → 0, 01 → 1, 10 → 1, 11 → 0. L'uscita vale 1 quando i due ingressi sono **diversi**.

</details>

### 🎯 5.4 · Somma a quattro bit 🔍 ✏️

**Consegna.** Calcola 1011 + 0110 in colonna, con i riporti. Scrivi il risultato in binario e in decimale. Perché il risultato ha una cifra in più degli addendi?

<details>
<summary>🃏 <b>5.4 — Soluzione</b></summary>

Colonne da destra: 1+0 = 1; 1+1 = 10 → 0, riporto 1; 0+1+1 = 10 → 0, riporto 1; 1+0+1 = 10 → 0, riporto 1; 0+0+1 = 1. Risultato: **10001** = 17 (11 + 6). Ha una cifra in più perché il riporto finale non trova posto nelle quattro colonne.

</details>

### 🎯 5.5 · Ripasso: controlla con le conversioni ✅ ✏️

**Consegna.** Converti in decimale 1001, e in esadecimale 1010 e 1100 1000.

<details>
<summary>🃏 <b>5.5 — Soluzione</b></summary>

1001 = 9 · 1010 = A · 1100 1000 = C8 (cioè 200 in decimale).

</details>

---

<a id="progettare-circuiti"></a>
## Parte 6 · Progettare circuiti con porte logiche ✅ 🔍

Questa parte introduce la **progettazione**: parti da una richiesta, decidi che cosa significano gli ingressi, traduci la richiesta in porte e controlli il risultato con una tabella. Progettiamo circuiti usando porte già conosciute; non costruiamo le porte transistor per transistor.

### 🟢 6.1 · Un armadietto si apre con due chiavi valide ✅

**Caso inventato.** Un armadietto del laboratorio si apre solo quando sono validi sia il codice sia il badge.

<details>
<summary>🃏 <b>6.1 — Progetto svolto</b></summary>

**Progetto svolto.**
1. Definisco gli ingressi: `C = 1` se il codice è valido; `B = 1` se il badge è valido.
2. Definisco l'uscita: `A = 1` se l'armadietto si apre.
3. La frase dice «codice valido **e** badge valido». Scelgo quindi una porta AND.
4. Disegno il circuito e controllo tutte le combinazioni:

```text
C (codice valido) ──┐
                    ├─[ AND ]── A (armadietto aperto)
B (badge valido) ───┘
```

| C | B | A |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

📌 **Controllo.** L'uscita vale 1 soltanto quando entrambi gli ingressi valgono 1, proprio come chiede la consegna.  
⚠️ **Errore comune.** Scegliere OR: con OR l'armadietto si aprirebbe anche con una sola chiave valida.
</details>

### 🎯 6.2 · Due interruttori accendono la stessa lampada ✅ ✏️

**Consegna (scenario inventato).** Una lampada si accende se l'interruttore vicino alla porta **oppure** quello vicino al letto è acceso. Chiama gli ingressi `P` e `L`, e l'uscita `S`. Disegna un circuito con la porta giusta e completa la tabella di verità.

| P | L | S |
|:-:|:-:|:-:|
| 0 | 0 | `___` |
| 0 | 1 | `___` |
| 1 | 0 | `___` |
| 1 | 1 | `___` |

<details>
<summary>🃏 <b>6.2 — Soluzione</b></summary>
La frase dice «oppure», quindi uso OR. La lampada è spenta solo quando entrambi gli interruttori sono spenti.
<pre><code>P (porta) ──┐
            ├─[ OR ]── S (lampada accesa)
L (letto) ──┘</code></pre>
Tabella: 00 → 0; 01 → 1; 10 → 1; 11 → 1.
</details>

### 🎯 6.3 · Un sensore accende l'allarme ✅ ✏️

**Consegna (scenario inventato).** Un sensore dà `C = 1` quando una finestra è chiusa e `C = 0` quando è aperta. L'allarme `A` deve valere 1 quando la finestra è aperta. Disegna il circuito più semplice e completa la tabella.

| C | A |
|:-:|:-:|
| 0 | `___` |
| 1 | `___` |

<details>
<summary>🃏 <b>6.3 — Soluzione</b></summary>
Serve NOT, perché l'allarme deve avere il valore opposto al segnale del sensore.
<pre><code>C (finestra chiusa) ──[ NOT ]── A (allarme)</code></pre>
Tabella: se C = 0, A = 1; se C = 1, A = 0.
</details>

### 🎯 6.4 · Una spia segnala due sensori diversi ✅ ✏️

**Consegna (scenario inventato).** Due sensori producono i segnali `X` e `Y`. La spia `D` deve accendersi solo quando i sensori hanno valori diversi. Quale porta scegli? Disegnala e completa la tabella.

| X | Y | D |
|:-:|:-:|:-:|
| 0 | 0 | `___` |
| 0 | 1 | `___` |
| 1 | 0 | `___` |
| 1 | 1 | `___` |

<details>
<summary>🃏 <b>6.4 — Soluzione</b></summary>
Scelgo XOR: la sua uscita vale 1 quando i due ingressi sono diversi.
<pre><code>X ──┐
    ├─[ XOR ]── D (sensori diversi)
Y ──┘</code></pre>
Tabella: 00 → 0; 01 → 1; 10 → 1; 11 → 0.
</details>

### 🎯 6.5 · Progetta una regola con due porte 🔍 ✏️

**Consegna (scenario inventato).** Una spia si accende se il **sensore di presenza è attivo** e, inoltre, è attivo **o il sensore di buio o il comando manuale**. Chiama gli ingressi `P` (presenza), `B` (buio), `M` (comando manuale) e l'uscita `S`. Scrivi la regola usando AND e OR, disegna il circuito e calcola l'uscita in questi casi:

| P | B | M | S |
|:-:|:-:|:-:|:-:|
| 1 | 1 | 0 | `___` |
| 1 | 0 | 1 | `___` |
| 0 | 1 | 1 | `___` |

<details>
<summary>🃏 <b>6.5 — Soluzione</b></summary>
La regola è `P AND (B OR M)`: prima OR raccoglie buio e comando manuale, poi AND richiede anche la presenza.
<pre><code>B ──┐
    ├─[ OR ]──┐
M ──┘         ├─[ AND ]── S
P ────────────┘</code></pre>
Le uscite sono: 1) 1; 2) 1; 3) 0. Nel terzo caso, anche se B OR M vale 1, P vale 0 e l'AND finale spegne la spia.
</details>

---

## 🚪 Uscita

Scrivi su un foglio, senza guardare gli appunti:
1. un esercizio che hai fatto da solo e che ti è riuscito;
2. un errore che hai commesso e come l'hai corretto;
3. una domanda per il docente.

---

## 📚 Fonti e risorse

- [Apollo 11 Lunar Surface Journal: Program Alarms (NASA)](https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.1201-fm.html): i codici 1201 e 1202 e il loro significato. Leggi la parte introduttiva.
- [CrowdStrike, Tech Alert del 19 luglio 2024](https://www.crowdstrike.com/wp-content/uploads/2024/07/Tech-Alert-Windows-crashes-related-to-Falcon-Sensor-2024-07-19.pdf): il comunicato ufficiale sull'errore. Serve a capire il loop di riavvio, non a fare operazioni sul PC.
- [Computer History Museum: 9 settembre 1947](https://www.computerhistory.org/tdih/september/9/) e [Smithsonian: registro con la falena](https://www.si.edu/object/log-book-computer-bug:nmah_334663): il caso del Mark II.
- [Apollo Guidance Computer, documentazione MIT (klabs.org)](https://www.klabs.org/history/history_docs/mit_docs/1716.pdf): le porte NOR del computer di bordo. Per curiosi.
- Gli scenari del telefono, dell'allarme di casa e i valori di 1.2 (5, 3, 2 ms) sono **verosimili e inventati**.

---

⬅️ [S6 - Ripasso attivo](%28STU%29%201CI%20nov-dic%20S6%20-%20Ripasso%20attivo.md)

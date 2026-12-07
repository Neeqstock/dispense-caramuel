		⬅️ [S4 - NAND](%28STU%29%201CI%20nov-dic%20S4%20-%20NAND.md) · 🏠 [Indice](../README.md) · [S6 - Ripasso attivo](%28STU%29%201CI%20nov-dic%20S6%20-%20Ripasso%20attivo.md) ➡️

# ➕ XOR e la somma

**1CI · Novembre-Dicembre · S5 · Teoria**
⏱️ **Tempo di studio: circa 15 minuti per i soli ✅** · 🔍 altri 15 · 🤓 facoltativo · nessun compito a casa obbligatorio.

>**Legenda:** ✅ da sapere · 🔍 per capire fino in fondo · 🤓 facoltativo, per curiosi · 📜 storia · 🧪 esempio · ✏️ da fare · ⚠️ errore comune · 🎮 gioco · 🛠️ strumento · 🎬 video · 💭 da pensare · 🚪 uscita · 🃏 flashcard: rispondi a voce, poi apri per controllare

<img src="Allegati/1ci-nov-dic-s5-xor-e-la-somma-mappa-html-1.svg" alt="Mappa mentale: XOR e la somma" width="100%">

## 📜 Una macchina che sa contare

Un circuito non sa che cosa sia un numero: è fatto solo di interruttori che lasciano passare la corrente oppure no. Eppure, ogni volta che il tuo telefono calcola quanta batteria è rimasta, o che una calcolatrice dice che 7 + 5 fa 12, **un circuito sta sommando**. Lo fa usando soltanto porte come quelle che conosci già (NOT, AND, OR, NAND).

Nel novembre del 1937 un ricercatore dei Bell Laboratories, George Stibitz, costruì un circuito a **relè** che sommava numeri binari. Un relè è un interruttore che si chiude da solo quando passa corrente in una piccola bobina. Stibitz chiamò il suo circuito **Model K**, con la K di *kitchen*, cucina: secondo la storia, lo montò sul tavolo della sua cucina. Nello stesso periodo Shannon scriveva la sua tesi. Due persone diverse, nello stesso anno, capirono che gli interruttori possono fare i conti.

In questa dispensa ricostruiamo, con le porte che già conosci, un circuito che somma come quello di Stibitz. Alla fine saprai perché 1 + 1 fa 10.

<img src="Allegati/model-k-adder-1936.jpg" width="420" alt="Sommatore a relè Model K: due grandi bobine e contatti elettrici montati su una base di legno">

*Didascalia: il sommatore a relè Model K di George Stibitz, conservato al Computer History Museum.*

🎮 **In classe sommiamo con i cartelli:** due file di compagni tengono in mano cartelli «0» e «1» e il docente fa il riporto.

## ➕ Somma di due bit

### ✅ Le quattro somme

Un **bit** è una cifra binaria: può essere solo 0 oppure 1. Se sommi due bit, A e B, ci sono solo quattro casi possibili:

| A | + | B | = |
| --- | --- | --- | --- |
| 0 | + | 0 | 0 |
| 0 | + | 1 | 1 |
| 1 | + | 0 | 1 |
| 1 | + | 1 | **10** |

🧪 **Prevedi.** Nell'ultima riga, perché il risultato ha **due** cifre? Pensa al decimale: quando fai 9 + 1, che cosa succede?

In decimale, 9 + 1 dà 10: la colonna delle unità può contenere una sola cifra, quindi scrivi 0 e **riporti** 1 alla colonna successiva, quella a sinistra. In binario succede la stessa cosa con 1 + 1. Il risultato è `10`: scrivi **0** nella colonna e riporti **1** alla colonna a sinistra. Per questo ogni somma di due bit ha **due risultati**, che chiamiamo uscite:

- **S** (*somma*) è la cifra che scrivi nella colonna;
- **C** (*carry*, riporto) è la cifra che passa alla colonna successiva.

| A | B | C (riporto) | S (somma) |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | **1** | **0** |

*Didascalia: se metti C e S uno accanto all'altro (CS), leggi sempre la somma in binario: 00, 01, 01, 10.*

⚠️ **Errore comune.** `1 + 1 = 2` è vero come quantità, ma in binario la cifra 2 non esiste. Il numero due si scrive **10**.

<details>
<summary>🃏 <b>Quanto fa 1 + 1 in binario?</b></summary>
10: si scrive 0 e si riporta 1.
</details>
<details>
<summary>🃏 <b>Quali sono le due uscite della somma di due bit?</b></summary>
La somma S (la cifra che resta) e il riporto C (la cifra che passa alla colonna successiva).
</details>

✏️ **Spiega a voce (1 min).** Quando il riporto vale 1? Rispondi con una frase.
<details>
<summary>🃏 <b>Soluzione</b></summary>
Il riporto vale 1 solo quando A e B valgono tutti e due 1: in quel caso la somma è 10, quindi scrivo 0 e riporto 1. In tutti gli altri casi il riporto vale 0.
</details>

## 🔀 XOR: la porta della somma

### ✅ Vale 1 se gli ingressi sono diversi

Guarda la colonna **S** della tabella: vale 1 quando A e B sono **diversi**, e vale 0 quando sono uguali. Questa funzione ha un nome: **XOR** (*eXclusive OR*, «OR esclusivo»). Si scrive anche ⊻. Corrisponde alla frase «o l'uno o l'altro, **ma non tutti e due**». In S3 ti avevo avvisato: l'OR dei circuiti è vero anche quando sono veri tutti e due gli ingressi, mentre lo XOR in quel caso dà 0.

| A | B | A OR B | A XOR B |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | **0** |

*Didascalia: le colonne OR e XOR sono uguali, tranne nell'ultima riga.*

<u>Una porta XOR dà 1 quando i suoi due ingressi sono diversi, e dà 0 quando sono uguali.</u>

<details>
<summary>🃏 <b>Quando vale 1 uno XOR?</b></summary>
Quando i due ingressi sono diversi.
</details>
<details>
<summary>🃏 <b>In che cosa lo XOR differisce dall'OR?</b></summary>
Con tutti e due gli ingressi a 1 l'OR dà 1, lo XOR dà 0.
</details>

### 🔍 XOR con le porte che già conosci

Puoi costruire lo XOR con porte che già conosci, partendo dalla frase: «**almeno uno è 1, ma non tutti e due**». La frase ha due pezzi:

- «almeno uno è 1» è la porta `A OR B`;
- «non tutti e due» è la porta `NOT (A AND B)`, perché `A AND B` vale 1 proprio quando sono 1 tutti e due, e il NOT lo capovolge.

Le due condizioni devono valere insieme, quindi le colleghi con un AND:

`A XOR B = (A OR B) AND NOT (A AND B)`

Per controllare, prendi la riga con A = 1 e B = 1. L'OR dà 1, l'AND dà 1 e quindi `NOT (A AND B)` dà 0. Il risultato finale è `1 AND 0 = 0`, come deve essere per lo XOR.

<details>
<summary>🃏 <b>Come si descrive lo XOR con le parole?</b></summary>
Almeno uno è 1, ma non tutti e due.
</details>

## 🧮 Il semisommatore

### ✅ Una XOR e una AND

Ora il colpo di scena: guarda di nuovo le due colonne della tabella delle somme.

- La colonna **S** è identica alla tabella dello XOR, quindi `S = A XOR B`.
- La colonna **C** è identica alla tabella dell'AND (vale 1 solo con A = 1 e B = 1), quindi `C = A AND B`.

Per sommare due bit bastano perciò **due porte**: uno XOR che calcola la somma S e un AND che calcola il riporto C. Questo circuito si chiama **semisommatore** (in inglese *half adder*).

<iframe src="Allegati/s5-semisommatore.html" title="Semisommatore interattivo: cambia A e B e osserva somma S e riporto C" width="100%" height="400" style="border:0;max-width:640px" loading="lazy"></iframe>

🎮 **Prova:** [apri il semisommatore interattivo](https://neeqstock.github.io/dispense-caramuel/1CI%20-%20Informatica/2%20NOV-DIC/Allegati/s5-semisommatore.html), cambia A e B e guarda quali uscite si accendono.

*Didascalia: il semisommatore. A e B entrano in due porte (XOR e AND): da una esce la somma S, dall'altra il riporto C.*

Il nome è onesto: è «mezzo» sommatore, perché non sa gestire un riporto che arriva dalla colonna precedente. Serve per le somme più lunghe, e tra poco vediamo come.

<details>
<summary>🃏 <b>Quali due porte formano un semisommatore?</b></summary>
Uno XOR per la somma S e un AND per il riporto C.
</details>
<details>
<summary>🃏 <b>Come si legge l'uscita CS del semisommatore?</b></summary>
Il numero di due cifre CS che esce dal semisommatore (la cifra C e poi la cifra S) è la somma in binario dei due bit. Per esempio, con A = 1 e B = 1 leggi C = 1 e S = 0, cioè `10`.
</details>

✏️ **Segui il segnale (2 min).** Nel semisommatore metti A = 1 e B = 1. Quanto vale l'uscita dello XOR? E quella dell'AND? Che numero binario leggi in CS?
<details>
<summary>🃏 <b>Soluzione</b></summary>
Lo XOR ha due ingressi uguali, quindi dà 0: S = 0. L'AND ha tutti e due gli ingressi a 1, quindi dà 1: C = 1. In CS leggo prima C e poi S, cioè `10`: è il numero due in binario, proprio 1 + 1.
</details>

## 🧱 Numeri più lunghi

### 🔍 Somma in colonna

Per sommare numeri a più cifre si procede **colonna per colonna, partendo da destra**, come in decimale. Il riporto di una colonna viene sommato nella colonna a sinistra.

🧪 **Esempio svolto.** Sommiamo `0110 + 0011` (cioè 6 + 3). Sopra le cifre scriviamo i riporti, ognuno sopra la colonna in cui viene sommato:

```text
  riporti:  1 1 0
            0 1 1 0
          + 0 0 1 1
          ---------
            1 0 0 1
```

Ecco i passi, da destra:

1. Prima colonna: `0 + 1 = 1`. Scrivo 1, nessun riporto.
2. Seconda colonna: `1 + 1 = 10`. Scrivo 0 e riporto 1 sulla colonna a sinistra.
3. Terza colonna: `1 + 0 + 1` (il riporto) `= 10`. Scrivo 0 e riporto 1.
4. Quarta colonna: `0 + 0 + 1` (il riporto) `= 1`. Scrivo 1.

Il risultato è `1001`, cioè 9 in decimale: 6 + 3 = 9.

<iframe src="Allegati/s5-somma-colonne.html" title="Somma binaria in colonna interattiva: scegli i bit e segui i riporti colonna per colonna" width="100%" height="400" style="border:0;max-width:640px" loading="lazy"></iframe>

🎮 **Prova:** [apri la somma interattiva](https://neeqstock.github.io/dispense-caramuel/1CI%20-%20Informatica/2%20NOV-DIC/Allegati/s5-somma-colonne.html), premi *Prossima colonna* e guarda il riporto spostarsi a sinistra. Poi cambia i bit e prova `5 + 6`.

*Didascalia: il riporto nasce in una colonna e passa a quella immediatamente a sinistra. Schema originale per questa dispensa.*

### 🔍 Il riporto che viaggia

Un semisommatore accetta due bit. Ma una colonna può riceverne **tre**: A, B e il riporto **R** dalla colonna a destra. Serve quindi un **sommatore completo** (*full adder*), che possiamo costruire così:

1. Il primo semisommatore somma **A + B**: produce la cifra provvisoria **T** e il riporto **C₁**.
2. Il secondo somma **T + R**: produce la cifra finale **S** e il riporto **C₂**.
3. Una porta **OR** raccoglie i due riporti: **C = C₁ OR C₂** va alla colonna a sinistra.

<iframe src="Allegati/s5-sommatore-completo.html" title="Simulazione guidata del sommatore completo: prevedi somma e riporto, poi segui i segnali" width="100%" height="1400" style="border:0;max-width:680px" loading="lazy"></iframe>

🎮 **Prova:** [apri la staffetta del riporto](https://neeqstock.github.io/dispense-caramuel/1CI%20-%20Informatica/2%20NOV-DIC/Allegati/s5-sommatore-completo.html). Prevedi S e C, controlla la risposta e segui i tre passaggi: osserva in quale semisommatore nasce il riporto. Puoi usare l'indizio e riprovare il livello.

<u>Il riporto può nascere nella prima oppure nella seconda somma: l'OR lo raccoglie in entrambi i casi.</u> Collegando più sommatori in fila si possono sommare numeri con più bit.

<details>
<summary>🤓 <b>Perché qui anche uno XOR può sostituire l'OR?</b></summary>
I due riporti non possono valere 1 insieme: se C₁ = 1, allora A e B sono entrambi 1, quindi T = A XOR B = 0 e C₂ = T AND R = 0. Su queste combinazioni OR e XOR danno lo stesso risultato.
</details>

<details>
<summary>🃏 <b>Perché per le colonne a sinistra non basta un semisommatore?</b></summary>
Perché ricevono tre bit (due da sommare e il riporto della colonna precedente), mentre il semisommatore ne gestisce solo due.
</details>
<details>
<summary>🃏 <b>Come è fatto un sommatore completo?</b></summary>
Il primo semisommatore somma A e B; il secondo somma la cifra provvisoria con il riporto in ingresso. Un OR raccoglie i riporti delle due somme: basta che ne sia nato uno. Per esempio, con 1 + 0 + 1 il riporto nasce nella seconda somma.
</details>

✏️ **Ripasso nascosto (3 min).** Somma `0110 + 0111` in colonna, scrivendo i riporti. Poi converti il risultato in decimale e in esadecimale, come a settembre-ottobre: i tre numeri devono essere coerenti.
<details>
<summary>🃏 <b>Soluzione</b></summary>
Da destra: `0 + 1 = 1` (nessun riporto); `1 + 1 = 10` (scrivo 0, riporto 1); `1 + 1 + 1 = 11` (scrivo 1, riporto 1); `0 + 0 + 1 = 1`. Il risultato è `1101`. In decimale è 8 + 4 + 1 = 13, che coincide con 6 + 7. In esadecimale `1101` è la cifra D, perché i quattro bit valgono 13 e la cifra D rappresenta 13.
</details>

## 🤓 Per curiosi

### 🤓 Il bit di parità

Il **bit di parità** è un bit aggiunto a un messaggio per controllare se è cambiato durante la trasmissione. Con la **parità pari**, lo scegliamo in modo che il numero totale di bit a 1 sia pari.

Per trovarlo basta combinare i bit del messaggio con lo XOR: `1 XOR 0 XOR 1 XOR 1 = 1`. Aggiungiamo quindi `1` a `1011` e inviamo `10111`.

<img src="Allegati/s5-bit-parita.svg" alt="Parità pari: a 1011 si aggiunge il bit 1. Il ricevente calcola lo XOR di tutti i bit: per 10111 ottiene 0; se un bit cambia e riceve 10011, ottiene 1 e rileva l'errore." width="100%">

*Didascalia: lo XOR controlla tutti i bit ricevuti, compreso quello di parità. Schema originale per questa dispensa.*

Se cambia **un solo bit**, il controllo rileva l'errore, ma non dice quale bit è cambiato. Se cambiano due bit, l'errore può passare inosservato.

### 🤓 XOR come interruttore che inverte

Se il secondo ingresso dello XOR è 1, l'uscita è il **contrario** del primo ingresso (`A XOR 1 = NOT A`). Se il secondo ingresso è 0, l'uscita è uguale al primo (`A XOR 0 = A`). Per questo lo XOR compare in tanti trucchi: il secondo ingresso decide se il primo viene capovolto oppure no.

### 🤓 Lo XOR con sole NAND

Bastano quattro porte NAND per costruire uno XOR. Collegale così: `N1 = NAND(A,B)`, `N2 = NAND(A,N1)`, `N3 = NAND(B,N1)`, `XOR = NAND(N2,N3)`. Controlla il risultato con la tabella a quattro righe: se torna, hai costruito uno XOR usando un solo tipo di porta.

### 🤓 Il sommatore di Stibitz

Nel novembre 1937, al Bell Labs, George Stibitz costruì un sommatore binario a relè e lo chiamò Model K («kitchen»: secondo la storia, lo montò sul tavolo della sua cucina). Fu uno dei primi passi verso i calcolatori a relè che hai visto in foto in S3, e poi verso i computer elettronici.

### 🤓 Chi scrive le regole

Immagina un programma che usa la media dei voti per ordinare le candidature a una borsa di studio. Il computer esegue il calcolo, ma sono le persone a scegliere quali voti considerare e quanto pesa ciascuno.

💭 Che cosa racconta quella media di una persona? Che cosa lascia fuori? Chi dovrebbe controllare se le regole sono giuste?

## 🎮 Nandgame

Nei livelli successivi del gioco si costruiscono prima lo XOR e poi il semisommatore, usando le NAND di S4. È la sfida facoltativa di oggi. A coppie, in due minuti, **prevedete** la tabella di verità prima di collegare le porte.

## ✏️ Metti alla prova

1. **Somme di due bit (✅, 3 min).** Completa la tabella di S e C per i quattro casi. Poi verifica che CS, letto come numero binario, coincida con A + B.
2. **Quale porta? (✅, 2 min).** Quale porta calcola il riporto? Quale porta calcola la cifra di somma? Rispondi con i nomi delle porte e con una frase.
3. **Trova l'errore (✅, 2 min).** Un compagno scrive `1 + 1 = 2` in binario. Che cosa gli risponderesti, in una frase?
4. **Somma in colonna (🔍, 5 min).** Calcola `0101 + 0110` scrivendo i riporti. Poi converti il risultato in decimale e controlla che coincida con 5 + 6.
5. **XOR a mano (🔍, 4 min).** Scrivi la tabella di `(A OR B) AND NOT(A AND B)`, riga per riga. Poi confrontala con la tabella dello XOR.
6. **Quattro NAND (🤓, facoltativo, 5 min).** Con la tabella di verità, controlla che le quattro NAND `N1 = NAND(A,B)`, `N2 = NAND(A,N1)`, `N3 = NAND(B,N1)`, `NAND(N2,N3)` diano lo XOR.

**🚪 Uscita.** Rispondi con tre azioni: 1) scrivi somma e riporto di `1 + 1` in binario; 2) spiega con una frase che cosa fa uno XOR; 3) scrivi quale porta calcola il riporto.

## 🔗 Dove andiamo

Sei partito da un interruttore che decide e sei arrivato a un circuito che somma: hai salito tutta la scala. Nella prossima settimana ripassiamo il bimestre, dal sistema operativo ai circuiti. Daremo anche un'occhiata a uno strumento per **disegnare** le decisioni.

## 📚 Fonti e risorse

- [Adder (Wikipedia, in inglese)](https://en.wikipedia.org/wiki/Adder_%28electronics%29): semisommatore e sommatore completo, con gli schemi. Guarda soprattutto le immagini.
- [Elettronica digitale -038- Semisommatore](https://www.youtube.com/watch?v=H5TYJOHxZYU) · SERGIO PRENLELOUP, **5 min 08 s**, in italiano: guarda la tabella e i due risultati del semisommatore.
- [George Stibitz (Wikipedia, in inglese)](https://en.wikipedia.org/wiki/George_Stibitz): chi era e il «Model K» del 1937. Leggi la sezione sulla sua carriera.
- [Nandgame](https://nandgame.com/): per chi vuole costruire il semisommatore da sé.
- **Crediti immagine:** «Half Adder», di Inductiveload, pubblico dominio, da [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Half_Adder.svg).
- **Crediti immagine:** «Model K adder 1936», di ArnoldReinhold, licenza [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), da [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Model_K_adder_1936_CHM.agr.jpg).

---

⬅️ [S4 - NAND](%28STU%29%201CI%20nov-dic%20S4%20-%20NAND.md) · 🏠 [Indice](../README.md) · [S6 - Ripasso attivo](%28STU%29%201CI%20nov-dic%20S6%20-%20Ripasso%20attivo.md) ➡️

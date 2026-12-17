# 3EI · Sistemi e Reti

## Settembre-Ottobre

### 🧭 Di che cosa parliamo

**Modello di Von Neumann**; **Registri e ciclo macchina**; **Indirizzi e gerarchia delle memorie**; **Cache, località e clock**

Come si passa da una macchina costruita per un solo compito a una macchina che cambia comportamento quando cambia il programma? Abbiamo già seguito la storia fino al modello di Von Neumann. Ora apriamo quella mappa: seguiamo un'istruzione per capire perché servono memoria, registri, calcolo, controllo e collegamenti. E scopriamo perché un processore velocissimo, a volte, resta ad aspettare. ⏳

### 📅 Dispense Settembre-Ottobre

- [x] [S1 - Dalle macchine alla CPU](1%20SETT-OTT/%28STU%29%203EI%20sett-ott%20S1%20-%20Dalle%20macchine%20alla%20CPU.md) — Come si passa da macchine con un solo lavoro a una CPU fatta di parti che conservano, calcolano e coordinano; dal relè al microprocessore e ai livelli di astrazione.
- [x] [S2 - La macchina di Von Neumann](1%20SETT-OTT/%28STU%29%203EI%20sett-ott%20S2%20-%20La%20macchina%20di%20Von%20Neumann.md) — Una macchina, tanti programmi: istruzioni e dati stanno nella stessa memoria.
- [x] [S3 - Registri e percorsi dei dati](1%20SETT-OTT/%28STU%29%203EI%20sett-ott%20S3%20-%20Registri%20e%20percorsi%20dei%20dati.md) — I piccoli «posti di lavoro» della CPU: chi tiene l'indirizzo, chi il dato, chi l'istruzione.
- [x] [S4 - Il ciclo macchina](1%20SETT-OTT/%28STU%29%203EI%20sett-ott%20S4%20-%20Il%20ciclo%20macchina.md) — Prelevare, interpretare, eseguire: seguiamo un programma passo dopo passo. ✅ 2026-10-29
- [x] [S5 - Indirizzi e gerarchia delle memorie](1%20SETT-OTT/%28STU%29%203EI%20sett-ott%20S5%20-%20Indirizzi%20e%20gerarchia%20delle%20memorie.md) — Quante celle si possono raggiungere con n bit, e perché nessuna memoria è insieme grande, veloce ed economica. ✅ 2026-10-29
- [/] [S6 - Cache, località e clock](1%20SETT-OTT/%28STU%29%203EI%20sett-ott%20S6%20-%20Cache%20localita%20e%20clock.md) — Tenere vicino ciò che servirà presto; il clock come ritmo, non come misura di tutto.
- [ ] [S7 - Ricostruire la macchina](1%20SETT-OTT/%28STU%29%203EI%20sett-ott%20S7%20-%20Ricostruire%20la%20macchina.md) — Ripasso: colleghiamo i pezzi e facciamo una prova di allenamento.
- **S8 - Verifica e recupero** — Verifica di teoria, lettura degli errori e recupero.

### ✏️ Esercizi

- [Eserciziario](1%20SETT-OTT/%28STU%29%203EI%20sett-ott%20-%20Eserciziario.md) — Sei dossier e un collaudo finale: un esercizio svolto per ogni argomento, gli altri da provare con la soluzione nascosta. Prima prova tu, poi apri la flashcard.

## Integrazioni

- [Linguaggio assembly: le basi](1%20SETT-OTT/%28STU%29%203EI%20-%20Linguaggio%20assembly%20base.md) — Completa le istruzioni usate negli esempi.

## Novembre-Dicembre

### 🧭 Di che cosa parliamo

**Memorie di massa**; **Boot e partizioni**; **Virtualizzazione**; **Pipelining e parallelismo**

Come rendiamo il computer capace di conservare i file da spento, di avviarsi da zero e di ospitare o eseguire più cose insieme? Seguiamo un filo pratico: *come si prepara un PC per installare un secondo sistema operativo come Linux, e come la CPU lavora su più compiti in parallelo*. 🧭

Confrontiamo memorie volatili e persistenti, **HDD e SSD**, formati e collegamenti (M.2, SATA, PCIe/NVMe, USB), frammentazione, TRIM e segnali di guasto SMART. Seguiamo **BIOS/UEFI, POST, bootloader e kernel**, poi MBR/GPT, partizioni EFI e di ripristino, ordine di avvio, Secure Boot e CSM, live USB e dual boot con GRUB.

Con **host, guest e hypervisor** vediamo come una macchina virtuale condivide CPU, RAM e disco e che cosa cambia rispetto al dual boot. Infine: CISC/RISC, **pipeline a cinque stadi**, latenza e throughput, hazard; concorrenza e parallelismo, core e thread, legge di Amdahl e uso di thread e processi in Python con i limiti del GIL.

<details open>
<summary>🗺️ <b>Mappa del programma di novembre-dicembre</b></summary>
<table>
  <tr>
    <td rowspan="4" valign="middle"><b>Sistemi 3EI</b></td>
    <td valign="top"><code>╭──</code></td>
    <td valign="top"><b>S1 · Memorie di massa</b> — Volatile vs persistente, HDD e SSD, formato vs interfaccia, frammentazione, TRIM, settori danneggiati e SMART</td>
  </tr>
  <tr>
    <td valign="top"><code>├──</code></td>
    <td valign="top"><b>S2 · Accensione e partizioni</b> — Sequenza di boot, BIOS/UEFI, MBR e GPT, partizione EFI, Secure Boot, live USB e dual boot con GRUB</td>
  </tr>
  <tr>
    <td valign="top"><code>├──</code></td>
    <td valign="top"><b>S3 · Virtualizzazione</b> — Host, guest, hypervisor di tipo 1 e 2, risorse condivise, isolamento e confronto con il dual boot</td>
  </tr>
  <tr>
    <td valign="top"><code>╰──</code></td>
    <td valign="top"><b>S4 · Pipelining e parallelismo</b> — CISC vs RISC, pipeline a 5 stadi e hazard, concorrenza vs parallelismo, Amdahl e GIL Python</td>
  </tr>
</table>
</details>

### 📅 Dispense Novembre-Dicembre

- [ ] [S1 - Memorie di massa](2%20NOV-DIC/%28STU%29%203EI%20nov-dic%20S1%20-%20Memorie%20di%20massa.md) — Volatile e persistente, HDD e SSD, formato e interfaccia, frammentazione, TRIM, settori danneggiati e SMART.
- [ ] [S2 - Dall'accensione al sistema operativo](2%20NOV-DIC/%28STU%29%203EI%20nov-dic%20S2%20-%20Dall%27accensione%20al%20sistema%20operativo.md) — Sequenza di boot, BIOS/UEFI, MBR e GPT, partizione EFI, ordine di avvio, live USB e dual boot con Linux.
- [ ] [S3 - Virtualizzazione](2%20NOV-DIC/%28STU%29%203EI%20nov-dic%20S3%20-%20Virtualizzazione.md) — Host, guest, hypervisor, condivisione e isolamento delle risorse, confronto con il dual boot.
- [ ] [S4 - Pipelining, parallelismo e set di istruzioni](2%20NOV-DIC/%28STU%29%203EI%20nov-dic%20S4%20-%20Pipelining%2C%20parallelismo%20e%20set%20di%20istruzioni.md) — CISC/RISC e legame col parallelismo, pipeline a cinque stadi e hazard, basi di parallelismo, GIL e `concurrent.futures` in Python.
- [ ] [S5 - Ripasso e collegamenti](2%20NOV-DIC/%28STU%29%203EI%20nov-dic%20S5%20-%20Ripasso%20e%20collegamenti.md) — Riepilogo del bimestre, tre strade per Linux a confronto, esercizi graduati e quattro mazzi di flashcard separati per dispensa (S1–S4).
- **S6 - Verifica** — Verifica di teoria e recupero.

### ✏️ Esercizi e simulazioni

- [Eserciziario](2%20NOV-DIC/%28STU%29%203EI%20nov-dic%20-%20Eserciziario.md) — Quattro dossier (S1–S4) con casi reali, un esercizio svolto per argomento e esercizi da provare con soluzione nascosta. Prima prova tu, poi apri la flashcard.
- [Operazione Boot](2%20NOV-DIC/Operazione%20Boot.html) — Gioco interattivo nel browser per ripassare le tappe dell'avvio del PC (S2).

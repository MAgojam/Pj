# Interazioni fra più grafici — attività futura Pj

Nota richiesta dall'autore il 24 novembre 2026, durante la verifica di MetaPj.
**Avviare dopo l'ingresso di Pj nella Libreria jamovi**, non durante l'attuale
valutazione. La richiesta alla Libreria è stata inviata; l'accettazione non è
ancora stata comunicata. Questo documento non introduce codice o nuove API.

## Obiettivo

Fornire helper pubblici per collegare più grafici degli stessi dati. Primo caso
concreto: selezionare uno studio nel forest e ritrovarlo evidenziato nel funnel,
e viceversa. Gli explorer Pj già presenti con pannelli collegati restano validi;
non forniscono oggi un collegamento generico fra risultati indipendenti.
In MetaPj il collegamento forest–funnel è stato esplicitamente rinviato.

## Capacità da progettare

- Identificatori stabili forniti dal modulo chiamante: niente abbinamenti per
  testo, posizione sullo schermo o nome dello studio, che può essere duplicato.
  Documentare gli effetti dei filtri: `source_row` non è sempre la riga globale.
- Gruppi di collegamento limitati alla singola analisi; nessuna interferenza
  fra moduli, analisi o copie degli stessi grafici.
- Hover coordinato, selezione/pinning con click o tastiera, selezione multipla
  mediante rettangolo/lasso dove supportata, cancellazione e ripristino.
- Distinguere evidenziazione da filtro/nascondimento. Le selezioni descrittive
  non modificano dati, esclusioni, modelli, pesi o intervalli e non lanciano
  automaticamente Python/R o il fitting. Dichiarare i riepiloghi eventualmente
  aggiornati sulla selezione e mantenerli separati dall'inferenza originale.
- Aspetto e comportamento coerenti: legenda, colori misurati, stato della
  selezione, focus accessibile, istruzioni e controlli delle dimensioni.

## Confine tecnico

Riutilizzare le librerie comuni mzGraphics e gli helper esistenti. Definire un
contratto pubblico di eventi/identità e verificare le capacità esposte dal
servizio, senza chiedere ai moduli consumer di interpretare il DOM privato dei
renderer. Considerare D3, Chart.js e Plotly e la successiva parità degli helper Rj;
conservare compatibilità con gli script e i servizi già distribuiti.

Gestire risorse condivise e budget del messaggio aggregato: più figure Plotly
inline possono superare il limite di trasporto del motore. Condivisione degli
asset, errori recuperabili e cache devono far parte del contratto pubblico,
senza duplicare librerie nei moduli consumer o lasciare risultati in attesa.

Le interazioni riguardano HTML. Definire esplicitamente quale stato venga
esportato in SVG/Image e nelle stampe; gli output nativi restano senza accordion
o zoom HTML e conservano il loro ridimensionamento.

## Verifica prima della distribuzione

Provare identità duplicate, mancanti/esclusi e filtri, più analisi aperte,
aggiornamenti e caricamento/salvataggio, selezione da ciascun grafico, tastiera,
reset, zoom dell'interfaccia e della figura, esportazioni e limiti di trasporto.
Controllare che non avvengano fitting inattesi né cambiamenti ai valori numerici.
Verificare i due interpreti dei moduli coinvolti e le piattaforme previste,
distinguendo sempre prove automatiche e accettazione visiva dell'autore.

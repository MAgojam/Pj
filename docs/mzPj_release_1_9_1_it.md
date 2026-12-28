# Pj 1.9.1 — candidata di sviluppo per jamovi 29

La candidata aggiunge l'Help nativo per Pj Editor e Pj Editor plus, con pagine
comuni ed esempi brevi eseguibili. L'autore conferma PASSED nella desktop
Windows per Pj/Pjp con Embedded e System, inclusi pj_numeric e spaziatura
dell'interazione. Non è una release: CI e accettazione desktop macOS restano
pendenti. Pj/Pjp è in attesa di valutazione per
l'inserimento nella Libreria ufficiale jamovi.

## Help

Il pannello Help di jamovi 29 segue l'editor selezionato. Undici pagine Markdown
offline coprono i due editor, esecuzione, dati/Output, risultati, grafici,
librerie, statistiche native, esempi e risoluzione dei problemi. Gli esempi
si eseguono soltanto dopo averli copiati nell'editor e premuto Run.

## Compatibilità della compilazione

La candidata dichiara **minApp 29.0.0**. jmvtools 29 costruisce la UI come
moduli ES per jamovi 29: questo pacchetto non deve essere dichiarato compatibile
con il loader legacy della 28. I metadati della versione UI sono leggibili
da esbuild e dal precedente workflow Browserify. La configurazione CI macOS
usa jamovi 29.0.1.0 e verifica i checksum dei due installer CDN.

La CI fissa Node 24.24.0, verifica le versioni prima della build e intercetta
le modifiche a tutti i sorgenti UI/Help. Registra le dipendenze disponibili
per interprete e le prove scientifiche non eseguite: l'assenza nell'embedded
non esclude i test di base o gli esempi Rust; un pacchetto installato ma guasto
fa fallire il controllo. Il System isolato deve fornire NumPy/SciPy per le
prove scientifiche. L'esecuzione sui runner macOS rimane pendente.

L'API del servizio Python rimane **1** e il backend statistico rimane
**pj_stats_rust 1.2.0** con 73 funzioni. La candidata aggiunge **pj_numeric 0.1.0**
come dodicesima libreria Python pura, con la dipendenza mpmath già inclusa.
Preparazione dati, effect size e interazione OLS/HC3 non richiedono più
NumPy/SciPy. Definizioni statistiche, firme e schema dei risultati sono
conservati; il calcolo usa liste, statistica standard e QR ridotta con
riortogonalizzazione. I riferimenti numerici restano distinti dai test runtime
portabili. Nessuna modifica al layout dell'editor. Gli esempi con import
espliciti NumPy/SciPy/pandas/statsmodels mantengono le proprie dipendenze.
Vedere [libreria numerica](mzPj_numeric.md) ed esempio autonomo 85.

La release pubblicata Pj 1.9.0 e i suoi requisiti precedenti rimangono distinti.
[Help nativo](../jamovi/docs/index.md) · [English notes](mzPj_release_1_9_1.md)

# Pj 1.9.0

Richiede jamovi 28.18.0 o successivo. Il servizio Python pubblico rimane API 1.

## Statistica nativa

Pj include pj_stats_rust 1.2.0: 73 funzioni native esportate, con 47 aggiunte per
distribuzioni e code, contingenza esatta, OLS multipla con HC3/VIF/diagnostiche,
presupposti e ranghi, dimensioni dell'effetto con intervalli, ricampionamento
parallelo deterministico, t-test su molte colonne, descrittive robuste,
Tukey–Kramer/Games–Howell e pianificazione prospettica t/ANOVA bilanciata.
I risultati numerici conservano la precisione floating-point. I generatori
bootstrap storici e le loro sequenze a parità di seed sono preservati.

Sorgenti Rust, helper Python e test indipendenti sono pubblici in
[pj_stats_rust](https://github.com/MAgojam/pj_stats_rust), al commit
`978513b5abb2af70390365e5cc29a8968b30c41d`. Pj include i binari verificati per
Windows x64, Linux x64, macOS Intel e Apple Silicon.

## Compatibilità e confezionamento

System Python non eredita PYTHONHOME/PYTHONPATH da jamovi; l'ambiente R genitore
rimane invariato. Su macOS la ricerca esclude l'interprete incluso in jamovi
quando si sceglie System. Il fallback completo colorsys di CPython si attiva
soltanto se manca il modulo standard e consente gli import di mpmath/SymPy.
Sono conservati licenza PSF e riferimenti della copia.

La finalizzazione del JMO elimina soltanto le copie OMV del pacchetto R
verificate come identiche. Restano i cinque originali della Data Library.
Sono inclusi i metadati dell'icona ribbon per le versioni jamovi che supportano
menuIcons.

## Esempi e manuali

Caricare da pjscript gli esempi 82–84, in ciascun editor e con ciascun interprete:

- 82_native_inference.py: modelli, presupposti, ranghi e contingenza.
- 83_native_resampling_effects.py: ricampionamento, intervalli e riproducibilità.
- 84_native_comparisons_power.py: confronti multipli, test per colonna,
  descrittive robuste e curve interattive di potenza prospettica.

I dati sono sintetici: non serve un Service né selezionare colonne del dataset.
I manuali delle librerie ITA/ENG comprendono metodi, limiti, esempi e tutte le
firme native, in Markdown, DOCX e PDF.

## Verifiche e limiti

La libreria nativa 1.2.0 supera 30 test unitari Rust e 90 test Python sui quattro
target, con riferimenti numerici indipendenti R/SciPy. I controlli backend Pj
esercitano entrambi gli interpreti sui quattro target. I test visivi Windows e
WSL2 sono PASSED con entrambi i Python. La CI non certifica il desktop macOS né
il sideload di un JMO scaricato in quarantena: restano prove separate.

Nei runtime Linux interessati il gancio nativo resta non utilizzabile: usare
width/height della singola funzione o Settings. L'adattatore OMV esterno usa
ancora campi ProtoBuf interni AnalysisOptions e richiede controllo quando cambia
il Core. Il collegamento fra più risultati grafici resta un futuro aggiornamento
dell'API.

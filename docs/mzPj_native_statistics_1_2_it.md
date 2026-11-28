# Statistica nativa 1.2.0 in Pj/Pjp

Aggiornamento di sviluppo del 28 novembre 2026: versione della libreria nativa,
non nuovo numero di release Pj. I DOCX/PDF pubblicati per Pj 1.8.0 descrivono
ancora Rust 1.1.0; questo supplemento documenta le aggiunte correnti.

```python
import pj_stats_rust as rust
print(rust.__version__)  # 1.2.0 nel JMO di prova aggiornato
```

Sono disponibili distribuzioni, test per contingenza, OLS multipla/HC3/VIF,
presupposti e ranghi, effect size/CI, bootstrap e permutazioni paralleli, t-test
su molte colonne, descrittive robuste, Tukey–Kramer/Games–Howell e pianificazione
di potenza per t/ANOVA. Questi calcoli non richiedono NumPy/SciPy nell'interprete.

La documentazione statistica canonica, con argomenti, esempi, assunzioni e limiti,
è nella [guida API italiana](https://github.com/MAgojam/pj_stats_rust/blob/main/API_1_2_IT.md).
Sorgenti e prove indipendenti sono nel [repository Rust](https://github.com/MAgojam/pj_stats_rust)
e nel suo [registro di validazione](https://github.com/MAgojam/pj_stats_rust/blob/main/VALIDATION.md).

## Prove in jamovi

Scripts → Load, quindi Run. Nessuno script Service o dataset selezionato è
necessario: i tre esempi usano dati sintetici e non modificano data/dataext.

| Script in pjscript/ | Verifica |
|---|---|
| 82_native_inference.py | Versione 1.2.0; tabelle OLS/HC3, modello, diagnostiche, ranghi, Fisher e quantili popolate |
| 83_native_resampling_effects.py | CI BCa/effect size, distinzione esatto/Monte Carlo, dati appaiati, riproducibilità seed/thread |
| 84_native_comparisons_power.py | Tukey/Games–Howell, riga di errore della sola colonna costante, descrittive robuste, numerosità intere e curve di potenza interattive |

Ripetere con entrambi i Python. Le misure di tempo sono locali, senza confronto
prestazionale con altri sistemi; i valori sintetici non sono benchmark clinici.

I numeri grezzi non sono arrotondati a quattro decimali. I generatori dei bootstrap
storici sono conservati. Le permutazioni nuove hanno limiti di enumerazione
espliciti. Il CI binomiale della mediana può essere non limitato con n piccolo;
quelli degli effetti sui ranghi sono asintotici. I CI dei test su molte colonne
non sono corretti per molteplicità; i loro p sì, sui test validi. Tukey/Games–Howell
hanno già p di famiglia: non applicare un'altra correzione Holm.

Potenza prospettica per disegni bilanciati: SD comune per gruppi indipendenti,
SD delle differenze per appaiati, dove n significa coppie; ANOVA one-way a effetti
fissi. Non sono previste correzioni automatiche per abbandoni, clustering o LMM.

## Compatibilità e confezionamento

Python System non eredita PYTHONHOME/PYTHONPATH di jamovi; l'ambiente R non cambia.
La ricerca Darwin esclude il Python interno a jamovi.app quando è richiesto
System. Il fallback colorsys completo di CPython interviene solo se lo stdlib
ne è privo. La prova desktop macOS e il sideload di JMO in quarantena rimangono
distinti dai test Windows e dalle compilazioni native in Actions.

Il compilatore installa direttamente una directory sorgente R: .Rbuildignore
da solo non basta per i duplicati OMV. Il finalizzatore in .github/scripts
rimuove solo copie identiche nel pacchetto R, mantenendo gli originali Data
Library e verificando tutti gli altri hash. Gli ingressi di build diversi da
quelli Windows/macOS aggiornati devono richiamarlo prima della distribuzione.

Il servizio OMV esterno mantiene l'adattatore a campi interni ProtoBuf in
R/mzPj_omv_service.R: punto da dichiarare al Team Core e ricontrollare a ogni
cambiamento del protocollo, non API pubblica garantita di jamovi.

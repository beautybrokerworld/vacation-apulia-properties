GATE: OPEN 2 (rounds used up)

Verifica del 30 novembre 2026. Progetto locale `vacation-apulia-properties`, branch `codex/vacation-apulia-local`. Nessun commit, push o deploy.

## Risultati tecnici

- Build Astro: completata, 30 pagine HTML (home, catalogo, 12 schede e privacy, in italiano e inglese).
- Controllo Astro/TypeScript strict: 0 errori, 0 warning, 0 hint sui 19 file sorgenti.
- 1.582 riferimenti interni a pagine, asset e ancore: nessun riferimento mancante.
- 86 fotografie: tutte le associazioni sorgenti, varianti responsive e descrizioni alternative in entrambe le lingue presenti.
- Catalogo generato: 7 case a Otranto, 1 a Lecce, 4 a Gallipoli.
- PDF cooking class: scaricato, intestazione PDF valida.
- Server locale: HTTP 200 per home e catalogo sulla porta 4322.

Il primo tentativo di build tramite npm ha selezionato il Node 22.12 installato sulla macchina, troppo vecchio per Astro. Build, check, server e verifiche sono stati eseguiti con il Node 26 già disponibile in `/opt/homebrew/bin/node`. Il progetto dichiara Node >=24 e include `.nvmrc` per Node 24; le istruzioni nel README preparano l’ambiente corretto. Installazione dipendenze: nessuna vulnerabilità segnalata dall’audit npm.

## Layout, accessibilità e comportamento

Screenshot e controlli headless alle larghezze 1440, 1024, 820, 768 e 390; percorso aggiuntivo a 320px. Screenshot in `shots/`, esclusi da Git. Ispezionati visivamente desktop, telefono e prime schermate tablet. Il kit di design non è stato modificato.

I controlli hanno verificato assenza di scorrimento orizzontale a 320px, collisioni e testo tagliato; etichette, alternative immagini, ordine dei titoli, focus visibile, skip link e stato del menu. Un primo controllo completo ha intercettato ricaricamenti del dev server durante le modifiche. Ripetuto sul build statico a 1440 e 390px: nessun errore delle sonde; passano moduli, form, hover, movimento ridotto, contenuti senza JavaScript, focus e controlli accessibili. Il controllo completo grezzo segnala 17 FAIL e 21 WARN: cinque categorie sono le eccezioni documentate sotto, le altre derivano dal requisito di sezioni su una griglia di schermi interi e da un collegamento mobile largo metà contenitore. Quest’ultimo è stato portato a larghezza intera nell’ultima rifinitura. I risultati grezzi sono in `.taste-skill/final-full/report.json`.

La galleria usa dialog HTML nativo, Escape, pulsante di chiusura e clic sullo sfondo. Il filtro lavora sui dati già caricati, conserva la città nell’URL e gestisce avanti/indietro; nessun polling o refetch. Il modulo valida i campi e prepara una bozza mailto: nessuna email reale è stata spedita durante i controlli. L’apertura del programma di posta e l’invio effettivo dipendono dalla configurazione del dispositivo dell’utente.

## Prestazioni

`perf.mjs`: 0 FAIL, 1 WARN.

| Misura | Desktop 1440 | Telefono 390 |
| --- | ---: | ---: |
| Trasferimento totale | 946,3 KiB | 862,7 KiB |
| Immagini | 749 KiB | 665,8 KiB |
| Richieste fallite | 0 | 0 |
| Famiglie / file font | 2 / 4 | 2 / 4 |
| Layout shift misurato | 0,001 | 0,000 |
| Contesti WebGL | 0 | 0 |

Il warning riguarda la variante della foto hero più larga del contenitore mobile: serve a conservare risoluzione nel ritaglio verticale della fotografia panoramica originale. I tempi CPU locali non sono una misura di rete pubblica o di Core Web Vitals reali.

## Controllo grafico ed eccezioni

Gate finale completato al terzo giro: cinque eccezioni documentate, 17 WARN non bloccanti e due FAIL aperti. Due segnalazioni residue del layout checker: `screen-height` per `#le-case` (circa 2,56 schermate a 390px) e `#servizi` (circa 2,42). Le quattro categorie e le quattro esperienze vengono conservate integralmente, su una colonna e con fotografie leggibili. Il riferimento fornito usa a sua volta sezioni con altezza basata sul contenuto. Non sono errori di compilazione o contenuti sovrapposti: la regola della skill richiede sezioni di uno o due schermi.

Cinque eccezioni esplicite registrate nel gate:

1. `card-layout`, categorie case: griglia uniforme richiesta dallo stile di riferimento e dalla natura delle quattro opzioni parallele.
2. `card-layout`, esperienze: stessa ragione, con tutti e quattro i servizi del Wix preservati.
3. `copy-headings`: il riconoscitore non identifica alcuni nomi italiani e inglesi di servizi come categorie concrete; villa, cooking class, wellness, eventi e concierge sono servizi effettivi della fonte.
4. `street-number`: Via Balsamo 9b è l’indirizzo pubblicato sul Wix fornito dall’utente, conservato come richiesto.
5. `phone-number`: il numero e i link telefono/WhatsApp provengono dal Wix fornito dall’utente, non sono recapiti inventati.

`copy-lint`: 0 FAIL, 1 WARN per cinque etichette introduttive. Conservate per distinguere località e attività. Altri warning editoriali riguardano verbi italiani non riconosciuti dal dizionario inglese, denominazione Contatti/Parliamo della tua vacanza, diversa temperatura delle fotografie originali, spaziatura fra sezioni e animazione fotografica consentita nel suo momento dedicato. I testi e le fotografie restano quelli dell’attività, senza correzioni fatte solo per aggirare il checker.

## Direzione e contenuti da confermare

Kind `service`; stile esplicitamente richiesto: avorio/oliva, Instrument Serif/Sans, hero editoriale e immagini originali, fondi piatti. Entrata hero, hover e un momento `picture-develops` fotografico; nessuno shader, scena o oggetto 3D. Voce diretta e informativa di ospitalità, con località e dotazioni concrete. Nessun nome coniato, fotografia sostitutiva, recensione o cifra commerciale inventata.

Prima della pubblicazione: conferma di prezzi, configurazioni e capienze discordanti, abbinamento delle foto riutilizzate dal Wix, dominio, informativa e dati legali dell’attività. Recapiti reali conservati; nessun indirizzo `.example` necessario. Il funzionamento locale della privacy e della bozza email è descritto nella pagina dedicata. Vedere README e `sources/CONTENT-AUDIT.md`.


## Aggiornamento 2 dicembre 2026 — contatti

Destinatario aggiornato a `federicaarsieni645@gmail.com` per contatti, servizi, privacy e modulo IT/EN. Il modulo ora esegue un POST nativo a FormSubmit, come nel progetto Puglia Real Estate 360, con validazione dei campi, honeypot e reCAPTCHA gestito dal fornitore. Sostituisce il precedente flusso mailto descritto nei controlli storici. Aggiornati i testi del modulo e della privacy. Conferma e antispam usano le pagine del servizio; nessuna conferma simulata. Nessuna email reale inviata durante le verifiche. Il destinatario deve confermare l’attivazione ricevuta da FormSubmit al primo invio; recapito reale da verificare dopo l’attivazione.

# Vacation Apulia Properties

Progetto Astro + TypeScript, separato da BBW Unified e da Puglia Real Estate 360. Sorgenti nel repository privato `beautybrokerworld/vacation-apulia-properties`. Nessun deploy del sito o invio di email è stato eseguito.

## Prova locale

Richiede Node 24 o successivo. Il file `.nvmrc` indica Node 24.

```sh
nvm install
nvm use
npm install
npm run dev
```

Apri [http://localhost:4322](http://localhost:4322).

```sh
npm run check
npm run build
npm run preview -- --port 4322
```

## Contenuti

- Home italiana e inglese, presentazione, quattro categorie di soggiorno e quattro esperienze.
- Catalogo di 12 alloggi, con filtro per Otranto, Lecce e Gallipoli. Il filtro si conserva nell’URL e supporta avanti/indietro.
- 24 pagine di dettaglio, gallerie ingrandibili da tastiera e selezione automatica della casa nel modulo.
- 86 fotografie originali recuperate dal Wix, incluse quelle presenti nel sorgente ma caricate in ritardo dalla galleria. Immagini WebP responsive con descrizioni alternative italiane e inglesi; font locali.
- PDF originale della cooking class salvato in `public/documents/cooking-class.pdf`.
- Email di contatto e destinatario del modulo: `federicaarsieni645@gmail.com`. Telefono, WhatsApp e collegamento alla sede su Google Maps mantengono i contatti del Wix.
- Modulo con validazione e invio diretto tramite FormSubmit a `federicaarsieni645@gmail.com`, con honeypot e controllo antispam del servizio. Non richiede un programma di posta.
- Pagina che descrive il comportamento privacy dell’anteprima; indicizzazione disabilitata.

## Fonti e dati da confermare

Contenuti: [Wix originale](https://federicaarsieni.wixsite.com/website-3). Stile: [Puglia Real Estate 360](https://puglia-real-estate-360.vercel.app), dal [repository fornito](https://github.com/beautybrokerworld/puglia-real-estate-360).

Le descrizioni sono state riordinate in italiano e inglese. Dati mancanti non inventati: capienza Maestrale e alcuni altri alloggi; capienze discordanti di Rosa dei Venti e Vento; configurazione della villa. Le tariffe di partenza di 50 € sono conservate come dato del sito originale, con richiesta di riconferma e senza presentarle come disponibilità o preventivo attuale.

Il Wix riutilizza alcune fotografie su schede diverse, anche fra località diverse. L’associazione alle schede è stata preservata: prima di pubblicare, il proprietario dovrà confermare l’abbinamento fra fotografie, strutture e località. I collegamenti social generici del template Wix sono stati esclusi, perché puntavano agli account Wix.

Prima della pubblicazione servono dominio definitivo, dati legali e informativa dell’attività, conferma di tariffe, capienze, dotazioni e immagini. Il modulo invia direttamente tramite FormSubmit. Al primo invio FormSubmit richiede l’attivazione del destinatario: aprire il link ricevuto a `federicaarsieni645@gmail.com`, controllando anche lo spam. Non servono chiavi API. La conferma di invio e il controllo antispam sono gestiti dal servizio. La consegna reale va verificata dopo l’attivazione; i controlli locali non inviano email.

## Modifiche

- `src/data/properties.ts`: testi, dotazioni, copertine e metadati degli alloggi.
- `src/data/photos.json`, `src/data/photo-alt.json`: varianti immagini e testi alternativi.
- `src/components/Home.astro`, `Services.astro`, `Contact.astro`: home, esperienze e contatto.
- `src/styles/site.css`: adattamenti al sistema visivo del riferimento.
- `DESIGN.md`: stile e fonti. `VERIFICHE.md`: controlli effettuati e limiti.
- `sources/wix-content.json`: testi originali e URL delle immagini per pagina.
- `sources/original-images`: fotografie originali, escluse dall’output pubblico.
- `scripts/collect-gallery-images.py`: recupera ulteriori immagini dal sorgente Wix.
- `scripts/prepare-images.py`: genera WebP responsive; richiede Python e Pillow.

Per configurare in seguito il dominio, impostare `SITE_URL`. Per consentire l’indicizzazione solo dopo le verifiche finali, impostare `PUBLIC_INDEXABLE=true`. I font e il kit visivo riutilizzati mantengono le rispettive licenze nella cartella `licenses`.
# vacation-apulia-properties
# vacation-apulia-properties

service — gestione e proposta di case vacanza nel Salento.

## Direzione richiesta

Riprendere il progetto Puglia Real Estate 360 fornito dall’utente: palette avorio/oliva, titoli Instrument Serif, testo Instrument Sans, grande titolo sopra una fotografia, fotografie rettangolari senza cornici, pulsanti sobri e ampio spazio. La richiesta esplicita di riutilizzare questo stile prevale sulle estrazioni casuali di palette, font e hero previste dalla skill. Riutilizzo autorizzato di CSS, kit e struttura dal repository di riferimento; contenuti sostituiti con Vacation Apulia Properties.

## Fonti, 30 novembre 2026

- [Riferimento pubblicato](https://puglia-real-estate-360.vercel.app/).
- [Codice del riferimento](https://github.com/beautybrokerworld/puglia-real-estate-360), in particolare `src/layouts/Layout.astro` e `src/styles/site.css`.
- [Fonte dei contenuti e delle foto](https://federicaarsieni.wixsite.com/website-3/).
- Screenshot desktop Firecrawl effettivamente ispezionato: `sources/design-reference.webp`. I valori sotto sono verificati nel CSS del repository, non stimati dal solo screenshot.

## Token

| Ruolo | Valore |
| --- | --- |
| Fondo | `#F5F1E8` |
| Superficie alternata | `#E9E5DB` |
| Testo | `#282923` |
| Secondario | `#5C6055` |
| Azione e accento | `#626B51` |
| Testo sui pulsanti | `#F5F1E8` |
| Titoli | Instrument Serif, peso 400 |
| Corpo | Instrument Sans, pesi 400 e 500 |
| Pulsanti | raggio 2px; altezza minima 48px |
| Griglia | 12 colonne, gap 24px |
| Contenitore | massimo 1280px; margini 80px desktop, 48px tablet, 24px telefono |

## Composizione

Home: hero editoriale con fotografia originale della terrazza; presentazione con foto che sviluppa il colore una sola volta; quattro categorie; quattro esperienze; contatto e footer. Ogni sezione desktop riempie almeno uno schermo. Su telefono le sezioni crescono con i contenuti, mantenendo l’ordine testo/fotografia e controlli raggiungibili.

Catalogo: tre colonne desktop, due tablet, una telefono. Filtro nativo per città, conteggio accessibile, URL condivisibile. Dettaglio: titolo e fotografia su due colonne, testo completo e dotazioni nella sezione seguente, galleria e contatto. Cataloghi e gallerie hanno altezza continua in base al contenuto: scelta ripresa dal riferimento, per non troncare o dilatare gli alloggi.

Intestazione fissa e opaca; marchio testuale Vacation Apulia / Properties, senza inventare un logo illustrato. Menu mobile a schermo intero fornito dal kit. Lightbox con dialog nativo, chiusura Escape, pulsante e clic sullo sfondo. Collegamenti e pulsanti reagiscono al passaggio del puntatore. Nessun carosello, timer, polling o richiesta periodica.

## Immagini e testi

86 immagini originali Wix, con provenienza per pagina nel JSON sorgente; nessuna fotografia stock o generata. Conversione WebP locale, varianti fino a 1920px senza ingrandire gli originali. Font serviti localmente. PDF cooking class originale.

Voce: ospitalità diretta, italiana, concreta; luogo e tipo di casa prima degli aggettivi. Promessa: assistenza nella scelta e durante il soggiorno. Nessuna recensione o statistica inventata. Dettagli discordanti o non presenti sono esplicitati nelle schede.

## Adattamenti rispetto al riferimento

Il catalogo Wix, più ampio, richiede filtri e schede aggiuntive. Il contatto locale usa una bozza email anziché ereditare il servizio FormSubmit del progetto di riferimento. Email, indirizzo e telefono reali provengono dal Wix e sono conservati come richiesto dall’utente, in deroga ai recapiti fittizi suggeriti dalla skill. Dominio definitivo e informativa dell’attività restano da definire per la pubblicazione.

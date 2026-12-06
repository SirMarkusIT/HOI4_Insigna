# Simboli NATO per Armate e Gruppi d'Armata (HOI4)

Mod per Hearts of Iron IV che aggiunge simboli in stile NATO ai badge delle
**armate** e dei **gruppi d'armata** nel pannello teatro / outliner, come nei
badge circolari colorati con simbolo bianco e numero di divisioni.

![anteprima](preview.png)

## Cosa fa

- Sostituisce gli sprite `GFX_theatre_army_shield` e
  `GFX_theatre_army_group_shield` (e le varianti `_selected`) con nuovi set di
  simboli.
- Ogni armata mostra un badge circolare **tintato con il colore dell'armata**
  (stesso meccanismo vanilla) con il simbolo in **bianco puro** sopra.
- Simboli armate (frame): X fanteria, ovale corazzata, ovale+X meccanizzata,
  punto artiglieria, diagonale cavalleria, chevron alpina, stella comando,
  vuoto.
- Simboli gruppi d'armata (frame): XXX, stendardo, stella, vuoto.
- Il frame **0 è il simbolo di fanteria / XXX**: è quello usato di default da
  tutte le armate appena create, quindi i badge appaiono subito senza dover
  personalizzare nulla.

## Installazione

1. Copia la cartella `simboli_armate_nato` e il file `simboli_armate_nato.mod`
   in `Documents/Paradox Interactive/Hearts of Iron IV/mod/`.
2. Avvia il launcher, attiva la mod nel set di gioco.

## Struttura

```
simboli_armate_nato/
├── descriptor.mod                      # metadati della mod
├── thumbnail.png
├── interface/
│   └── zzz_simboli_armate_nato.gfx     # override degli sprite (noOfFrames = 8 e 4)
└── gfx/army_icons/
    ├── army_icons.dds                  # strip armate: 8 frame da 27x32
    ├── army_selected_icons.dds
    ├── army_group_icons.dds            # strip gruppi: 4 frame da 33x32
    ├── army_group_selected_icons.dds
    └── army_icons.txt                  # lista insegne (un "icon = {}" per frame)
```

## Come funziona (breve)

- Le immagini sono strip **orizzontali** in **DDS non compresso 32bit**, frame
  da 27x32 (armate) e 33x32 (gruppi d'armata), esattamente come i file vanilla.
- L'arte usa **grigio chiaro (185)** per il disco: il gioco lo tinta con il
  colore assegnato all'armata. Il **bianco (255)** resta bianco: per questo i
  simboli sono bianchi su cerchio colorato.
- `gfx/army_icons/army_icons.txt` dichiara una voce `icon = {}` per ogni frame,
  nelle sezioni `army` e `army_group`; le sezioni `fleet`, `task_force`,
  `air_group`, ecc. sono mantenute con i conteggi vanilla.

## Personalizzare i simboli

Modifica `tools/generate_assets.py` (funzioni `sym_*` e liste `ARMY_SYMBOLS` /
`AG_SYMBOLS`) e rigenera gli asset:

```bash
pip install pillow
python3 tools/generate_assets.py
```

Lo script riscrive i 4 file `.dds` già nel formato corretto. Se cambi il
numero di frame, aggiorna anche `noOfFrames` in
`interface/zzz_simboli_armate_nato.gfx` e il numero di `icon = {}` in
`gfx/army_icons/army_icons.txt` (uno per frame, nello stesso ordine).

## Avvertenze

- `army_icons.txt` **sostituisce** quello vanilla: le insegne storiche dei DLC
  (es. "4. Armee" germanica) non saranno più selezionabili. I badge navali e
  aerei restano quelli originali.
- I salvataggi in cui avevi scelto un'insegna personalizzata possono mostrare
  un frame diverso (l'indice è salvato nel save).
- Incompatibile con altre mod che modificano `gfx/army_icons/` o gli sprite
  `GFX_theatre_army_shield*` / `GFX_theatre_army_group_shield*`.
- Testato sulla struttura file di HOI4 1.14–1.16 (sistema invariato dal patch
  1.6).

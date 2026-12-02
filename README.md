# Circular Grooves

A circular rhythm sequencer that runs entirely in the browser. Each track is a ring; one full turn is one bar.

Open `index.html` in a browser. There is no build step, no server, and no dependencies besides two Google Fonts.

## Playing

- **Add a step:** tap a grid point on a ring (starts at half velocity).
- **Velocity:** hold a step and drag up or down.
- **Nudge:** hold a step and drag sideways (only when the track is unlocked).
- **Remove:** tap a step without dragging.
- **Play / stop:** the ▶ button in the middle of the wheel, the one in the transport panel, or the space bar. **Tap tempo:** the Tap button or the T key (4 taps minimum, one decimal).
- **Undo:** Ctrl/Cmd + Z.

## Live recording

- The big dots are trigger pads: hit one to play its track's sound (keys Q, W, A, S match the four corners). The centre of a pad is loudest, the rim softer.
- Press ● in the middle of the wheel (or R) to arm recording; while playing, every hit is written into the pattern.
- A **quantized** track snaps the hit to its grid; a **free** track keeps your exact timing. The played timing is always kept, so unlocking a quantized track afterwards reveals how you actually played it.
- Each recording pass is one undo step.

## Tracks (corner clusters)

Each of the four corners holds one track: top left is the outer ring, then clockwise to the inner ring at bottom left.

- **Name (with ▾):** tap to open the track menu (sample, load your own sample, mute group, colour, preview, clear, remove); tap again to close.
- **Drag the name** to another corner to swap the two rings.
- **Switches** beside each dot, in the track colour: quantize lock (A/B between grid and free timing), solo (flower-of-life view), mute, and the grid subdivision slider (drag up/down: Off, 2, 3, 4, 6, 8 per beat).
- **Mute group:** grouped tracks cut each other off; on simultaneous hits the outer ring plays.

## Complex instruments

Sounds in a kit whose names start the same form one complex instrument with 2–4 sub-sounds, for example `Djembe slap` + `Djembe tone` → **Djembe**, or `Sangban` + `Sangban Stop` → **Sangban**. They are listed under **Complex instruments** at the bottom of a track's sound menu.

- A complex instrument plays on one ring, and its sub-sounds cut each other off (a mute group of their own).
- Each sub-sound has its own symbol on the ring and in the notation, chosen from its name: **Bass** (and Dun) = square, **Open** or **Tone** = full circle, **Slap** or **Mute** = X, anything else = empty circle. If two sounds of one instrument would get the same symbol, the later ones take the next free symbol. Their colours are slight variations of the instrument's colour.
- The sounds button (where simple instruments have solo) opens the instrument: the four corners become its sub-sounds. Tap a corner (or its name) to choose a sound, then tap the ring to place it, or play the pads live (record works here too). Tapping an existing step removes it. Esc or the sounds button goes back. The whole pattern keeps playing meanwhile.
- To make your own, name the files with a shared start and a last word per sound, e.g. `Conga open.wav`, `Conga slap.wav`, `Conga mute.wav`.

## Kits

The Kit menu at the top switches the whole drum kit. Each track gets the new kit's sound for its role (kick, snare, hat…).

- **Built-in:** synthesised sounds, always available.
- **Kits in `samples/`:** every folder in `samples/` is a kit. After adding one, run `python3 tools/make-kits.py` to update `samples/kits.json`. See `samples/README.md`. These only load when the app is served over http(s), not when `index.html` is opened directly from disk.
- **Open folder…:** use a folder from your own computer as a kit. It is kept in that browser.

## Patterns

- 8 slots under the wheel, saved automatically in the browser (localStorage; custom samples in IndexedDB).
- Tap a slot to load it; while playing it switches at the end of the bar and keeps the current tempo.
- Tap an empty slot to save the current pattern there.
- **Copy link** puts the pattern in the URL (custom samples are not included).
- **Export / Import file** saves a JSON bundle including custom samples. Drag and drop works for pattern files and audio files.

## Code layout

Everything is in `index.html`: CSS at the top, markup, then one script with sections for audio (synthesised drum kit, look-ahead scheduler), state, wheel rendering (SVG), pointer handling, transport, corner clusters, slots and import/export.

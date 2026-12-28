# Circular Grooves

A circular rhythm sequencer that runs entirely in the browser. Each track is a ring; one full turn is one bar.

Open `index.html` in a browser. There is no build step, no server, and no dependencies besides two Google Fonts.

## Playing

- **Add a step:** tap a grid point on a ring (starts at half velocity).
- **Velocity:** hold a step and drag up or down.
- **Nudge:** hold a step and drag sideways (only when the track is unlocked).
- **Remove:** tap a step without dragging.
- **Play / stop:** the ▶ button in the floating bar at the bottom, or the space bar.
- **Tempo:** the round button left of the wheel shows the tempo in BPM. Tapping it opens the tempo pop-up with the slider, a number field (40–220, one decimal; Enter or leaving the field applies it) and the **Tap** button (4 taps minimum). The T key taps the tempo anytime. Esc, a tap outside or the tempo button closes the pop-up.
- **Undo:** Ctrl/Cmd + Z.

## Beginner and Advanced

The switch at the top chooses how much the app shows. It only changes what you see and can pick, never how a pattern sounds.

The round **i** button next to the switch opens a short how-to-play guide as an overlay (close it with ✕, Esc or a click outside).

- **Beginner:** the essential sounds and controls. The grid subdivision is shared by all tracks (changing it on one changes it on all) and offers Off, 2, 3 and 4 per beat. Tracks are always quantized to it; with the grid Off, timing is free. There is no lock switch. Dragging a hit sideways moves it to the next or previous grid step (around the circle); dropped on another hit of the same track, it replaces that one. Complex instruments are not offered, Bougarabou, Ipu and Calebasse are left out of the sound menus, and locked tracks show only the grid position of each hit.
- **Advanced:** everything, plus:
- **Second wheel (Advanced):** **+ Second wheel** next to the Kit menu adds a wheel below the first, for up to 8 instruments in all. It has its own Kit menu, 8 pattern slots, Pattern panel, Clear button and Instruments count (in its bar above the wheel; wheel 1's count is at the top, before Beats); tempo, play/record and the petal and notation switches stay with wheel 1 and drive both. Its pads play with U, I, J, K. The notation moves under wheel 2 and shows both wheels (up to 8 lines). Undo covers both wheels. A round **2** switch beside wheel 1 (between the petal and notation switches) and a **1** switch beside wheel 2 jump between the wheels, keeping the wheel centre at exactly the same place on screen. **Remove wheel** hides it; its patterns stay saved (`rhythm-wheel.slots.w2`) and come back when it is added again.
- **Loading screen**: on opening, the logo and a Sató groove show while the playhead makes one turn (3 seconds), lighting each hit as it passes; then it fades out once the page has loaded. A tap skips it, and with reduced motion it shows without turning.
- **Traditional grooves** (panel beside the wheel): built-in grooves anyone can load with one tap. A groove loads onto wheel 1 without touching the pattern slots (undo goes back); tap an empty slot to keep your own version. Grooves with two wheels, other beat counts, 6/8 grids or complex instruments are listed under *Advanced* and only in Advanced mode; loading one switches the second wheel on. The grooves live in the `GROOVES` list in `app.html`: each wheel is a list of `[sound, grid, steps]` (sounds from the percussion kit, steps as beat positions such as `0`, `0.5`, `2/3`, or `[position, velocity]`), or a pattern exported from the app. It currently holds five grooves: Ijexá (Brazil), Congo (Soukous), Bembé bell (African standard bell), Rumba clave 2-3 (ternary) and, in Advanced mode, Sató / Gnawa (complex Atabaque instruments).
- **Clear** (left of the wheel) opens numbered circles 1–4 over the wheel, one per instrument: tap one to empty that instrument. The Clear button turns into **All** to empty every ring. The layer covers the wheel so no step is placed by accident; tap outside or press Esc to cancel. Undo brings the steps back.
- **Play and Rec** float in a pill at the bottom of the screen and stay there while you scroll, so both wheels can be started, stopped and recorded from anywhere. If the browser pauses the sound (a call, another app, a locked screen), the app wakes it, or stops cleanly so the next tap on Play starts again.
- **Step probability (Advanced):** right-click a hit (on a touch screen, hold it still for half a second): a bar opens above it, and sliding (or the bar's slider) sets how likely the hit is to play, from 10% to 100% in steps of 5%. Every pass decides anew, and a pass that is skipped shows no flash, pad pulse or playhead ring either. A hit below 100% is drawn fainter, with a ring around it that is as full as its probability; the status line shows it. Moving within the first half second still drags loudness or timing as before. Probability is saved with the pattern and also applies to MIDI notes.
- **Variants (Advanced):** press **Variants** in an instrument's menu to turn them on; it starts with A. **+** adds the next variant (up to D) as a copy of the one playing, **−** removes the last one (undo brings it back). Variants hold only the instrument's hits; sound, grid, colour and MIDI are shared. When stopped a variant changes at once; while playing, the button blinks and the change happens at the end of the cycle. Pressing **Variants** again turns them off: the instrument plays A and the others are kept. With two or more variants, press **Chain** and tap letters to build a chain (A A A B C is five taps); **−** at its end removes the last letter. Each cycle plays the next letter in a loop. A small letter by the instrument's name shows the variant playing (⟳ when the chain is on).
- **Two wheels on desktop:** on screens at least 1100 px wide, the second wheel sits beside the first, at the same height, with each wheel's pattern slots and panels under it and the joint notation across both. Narrower screens and phones keep the wheels one above the other.
- **Community grooves:** **Share a groove…** under the traditional grooves sends the groove on the wheel to the library as a `.cgroove` file (JSON, built-in sounds only), together with a small PNG picture of the wheel(s) drawn from the pattern (also saved next to the file in Drive and attached to the notification email), its name, the rhythm it is a version of, country or region, people or community, local instrument names, a description, where it was learned and how sure the contributor is, up to four links to videos or recordings, a credit name and an optional email. The text is shared under CC BY-SA 4.0; recordings are only linked, never uploaded. **Send** posts the file to a Google Apps Script that saves it in a Drive folder (set up once, see [tools/submissions/SETUP.md](tools/submissions/SETUP.md), then fill in `SUBMIT_URL` in app.html); **Save as .cgroove file** works without it, for email. Opening the app with `#review` adds a review panel: drop a file in, play and edit it, then **Approve** downloads the new `grooves/library.json` to upload to the repository. The app loads that file on start and lists its grooves under *From the community*, each with an **i** box showing its story, source, certainty, links and credit. Contributors' emails never go into the library. Several versions of one rhythm can sit side by side.
- **MIDI out (Advanced):** the Kit menu has two MIDI kits. **MIDI Drums** puts every instrument on channel 10 with General MIDI drum notes (Inst1: 36, 38, 41, 43 — kick, snare, low toms; the other instruments get hi-hats and cymbals, toms, bongos and congas, timbales and agogos, and so on); **MIDI Complex** puts Inst1 on channel 1, Inst2 on channel 2, up to Inst8 on channel 8, each with notes 36, 38, 41, 43. A MIDI wheel sends notes to the output picked next to the Kit menu instead of playing samples; the corner pads send notes too. Its instruments are called Inst1–Inst4 (Inst5–Inst8 on the second wheel) and every one is a complex instrument with up to four notes on one channel; the corners and sound corners show the note number, name and channel, e.g. `36 C2 (10)` (60 = C4, as Roland does). The instrument menu has an editable name, the channel, − and + for 1 to 4 notes and one field per note, and a **Mono/Poly** switch in place of Transpose and Volume (there is no sound list or Load sample). Every note gets its Note Off after the length chosen in the menu (**Length**: 1/16, 1/8, dotted 1/8 or 1 beat, default 1 beat, following the tempo); in **Mono** a new note on that instrument ends the previous one at once, in **Poly** notes overlap (only a repeat of the same note ends the earlier one). Velocity follows the hit's loudness. Notes are timestamped from the audio clock, so they leave with the look-ahead scheduler. Switching back to a sample kit restores the sample instruments, complex ones included; the hits stay. Names and notes are saved with the pattern; the MIDI kit and output are remembered in the browser and come back on reload only if MIDI permission was already granted. Web MIDI works in Chrome, Edge and Firefox on computers and Chrome on Android, not on iPhone or iPad (Safari has no Web MIDI), so the MIDI kits are hidden there.
- **MIDI clock follower (Advanced):** the **MIDI clock** switch in the tempo pop-up follows an external clock on the chosen input: the tempo comes from a straight line fitted through the last beat of clock ticks (24 per beat), so USB jitter is smoothed while tempo changes settle within a beat; Start and Continue (with Song Position) start the wheel on the downbeat, Stop stops it. While playing, every tick pulls the playhead towards the clock's beat (15% of the error per tick, at once from a quarter beat), so it stays locked; times go through the audio output clock, so the sound lines up with the device. Tested with a simulated clock at 120 and 100 BPM with ±2 ms jitter: beats land within about 1 ms after the first one; the very first downbeat after Start can be late by the audio output latency. Slider, number and Tap rest while following.
- **Beats (Advanced):** the **Beats** control under the first wheel (after Instruments) sets 3 to 9 beats per turn for both wheels, so odd meters work too. Up to 4 beats every grid is offered; 5–8 beats offer the grids 2, 3 and 4, and 9 beats 2 and 3 (a track on a grid no longer offered moves to the nearest one that fits). Beats is saved with wheel 1's pattern, like tempo, and travels in share links. Hits past the last beat are kept, hidden, and come back when the count grows. Beginner always uses 4 beats; new patterns start at 4.
  - **Grid per track**, including 6 and 8 per beat, and the **quantize lock** switch.
  - **Complex instruments** (see below).
  - **Played timing:** on a locked track, a dotted circle shows where a hit was actually played when it was off the grid.
  - **Transpose** (in the track menu): ±12 semitones, pitch-shifted with [Signalsmith Stretch](https://signalsmith-audio.co.uk/code/stretch/) so the sound keeps its length. To keep the strike sharp, the first 25 ms are plain resampled (as in a sampler) and blend into the stretched body. Each sound is rendered once per pitch when you release the slider.
  - **Volume** (in the track menu): 0–100 % per track.
  - Double-click either slider to reset it.

## Live recording

- The big dots are trigger pads: hit one to play its track's sound (keys Q, W, A, S match the corners as they sit on the keyboard). The centre of a pad is loudest, the rim softer.
- Press ● in the middle of the wheel (or R) to arm recording; while playing, every hit is written into the pattern.
- A **quantized** track snaps the hit to its grid; a **free** track keeps your exact timing. The played timing is always kept, so unlocking a quantized track afterwards reveals how you actually played it.
- Each recording pass is one undo step.

## Tracks (corner clusters)

Each of the four corners holds one track: top left is the outer ring, top right the second, bottom left the third and bottom right the innermost ring.

- **Name (with ▾):** tap to open the track menu (sound, load your own sample, colour, preview, clear, remove); tap again to close.
- **Sound menu:** sounds whose names start the same are grouped into a family (Djembe → Basstone, MuteSlap, Open, OpenSlap) that opens in a side menu; on phones it opens in place, with a back row. Single sounds are listed directly.
- **Drag the name** to another corner to swap the two rings.
- **Switches** beside each dot, in the track colour: quantize lock (A/B between grid and free timing), solo (flower-of-life view), mute, and the grid subdivision slider (drag up/down: Off, 2, 3, 4, 6, 8 per beat).

## Complex instruments

Sounds in a kit whose names start the same form one complex instrument with 2–4 sub-sounds, for example `Djembe slap` + `Djembe tone` → **Djembe**, or `Sangban` + `Sangban Stop` → **Sangban**. They are listed under **Complex instruments** at the bottom of a track's sound menu (Advanced mode only).

- A complex instrument plays on one ring, and its sub-sounds cut each other off: complex instruments are the mute groups (a slap stops a ringing tone).
- Each sub-sound has its own symbol on the ring and in the notation, chosen from its name: **Bass** (and Dun) = square, **Open** or **Tone** = full circle, **Slap** or **Mute** = X, anything else = empty circle. If two sounds of one instrument would get the same symbol, the later ones take the next free symbol. Their colours are slight variations of the instrument's colour.
- The sounds button (where simple instruments have solo) opens the instrument: the four corners become its sub-sounds. Tap a corner (or its name) to choose a sound, then tap the ring to place it, or play the pads live (record works here too). Tapping an existing step removes it. The instrument's switches stay in its own corner (corners without a sound show a dashed empty circle, which also closes the menu when tapped). Esc, the sounds button or a tap on empty background (beside the app, an empty corner, or outside the ring) goes back. The whole pattern keeps playing meanwhile.
- To make your own, name the files with a shared start and a last word per sound, e.g. `Conga open.wav`, `Conga slap.wav`, `Conga mute.wav`.

## Kits

The Kit menu under the first wheel switches the whole drum kit. Each track gets the new kit's sound for its role (kick, snare, hat…).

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

Everything is in `index.html` (plus `vendor/SignalsmithStretch.mjs`, loaded only when a track is transposed): CSS at the top, markup, then one script with sections for audio (synthesised drum kit, look-ahead scheduler), state, wheel rendering (SVG), pointer handling, transport, corner clusters, slots and import/export.

## Older iPads and iPhones

The app runs back to iOS 12 (Safari 12). A small compatibility script at the top of the page fills in what older Safari lacks, and only switches each part on when the browser is missing it, so current browsers are unaffected:

- touch and mouse input for browsers without pointer events (before iOS 13), including dragging without scrolling the page;
- layout refresh on rotation (no ResizeObserver before iOS 13.4), spacing for flex layouts (no flex gap before iOS 14.5), and square or round boxes sized by script (no `aspect-ratio` before iOS 15);
- the How to play box without `<dialog>` (before iOS 15.4), and plain colours instead of `color-mix` tints (before iOS 16.2);
- transposing by resampling where AudioWorklet is missing (before iOS 14.5): the sound also gets a little shorter or longer.

Build `index.html` with `python3 tools/build-index.py`: it refuses to build when `app.html` uses JavaScript that Safari 12 cannot run (`?.`, `??`, `||=` and similar); use `nn(value, fallback)` and `qf(element)` instead. To try the fallbacks in a current browser, open the page with `?compat` added to the address.

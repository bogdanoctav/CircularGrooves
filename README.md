# Rhythm Wheel

A circular rhythm sequencer that runs entirely in the browser. Each track is a ring; one full turn is one bar.

Open `index.html` in a browser. There is no build step, no server, and no dependencies besides two Google Fonts.

## Playing

- **Add a step:** tap a grid point on a ring (starts at half velocity).
- **Velocity:** hold a step and drag up or down.
- **Nudge:** hold a step and drag sideways (only when the track is unlocked).
- **Remove:** tap a step without dragging.
- **Play / stop:** the play button or the space bar. **Tap tempo:** the Tap button or the T key (4 taps minimum, one decimal).
- **Undo:** Ctrl/Cmd + Z.

## Tracks (corner dots)

Each of the four corners holds one track: top left is the outer ring, then clockwise to the inner ring at bottom left.

- **Dot:** tap to open the track menu (sample, load your own sample, mute group, colour, preview, clear, remove); tap again to close.
- **Drag a dot** to another corner to swap the two rings.
- **Switches** beside each dot, in the track colour: quantize lock (A/B between grid and free timing), solo (flower-of-life view), mute, and the grid subdivision slider (drag up/down: Off, 2, 3, 4, 6, 8 per beat).
- **Mute group:** grouped tracks cut each other off; on simultaneous hits the outer ring plays.

## Patterns

- 8 slots under the wheel, saved automatically in the browser (localStorage; custom samples in IndexedDB).
- Tap a slot to load it; while playing it switches at the end of the bar and keeps the current tempo.
- Tap an empty slot to save the current pattern there.
- **Copy link** puts the pattern in the URL (custom samples are not included).
- **Export / Import file** saves a JSON bundle including custom samples. Drag and drop works for pattern files and audio files.

## Code layout

Everything is in `index.html`: CSS at the top, markup, then one script with sections for audio (synthesised drum kit, look-ahead scheduler), state, wheel rendering (SVG), pointer handling, transport, corner clusters, slots and import/export.

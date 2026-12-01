# Sample kits

Each folder in here is one drum kit, and its audio files are the kit's sounds
(WAV, MP3, OGG, M4A, FLAC or AIFF; up to 64 per kit).

    samples/
      Acoustic/
        Kick.wav
        Snare.wav
        Hihat closed.wav
      808/
        ...

After adding or changing a kit, run `python3 tools/make-kits.py` from the project
folder. It rewrites `kits.json`, which is the list the app's Kit menu reads.

File names matter a little: when you switch kits, each track is given the sound
whose name matches its role (kick / bd, snare / sd, hat / hh, open hat / oh,
clap, rim / stick, tom, cowbell, shaker, crash / ride). Anything else is
assigned in order.

If this repository or the website is public, these files are public too, so only
add samples you are allowed to share.

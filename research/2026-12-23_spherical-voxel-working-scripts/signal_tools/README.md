# Signal tools

Three tools for reading waves on the voxel surfaces the way an electrical lab would. None of them steps anything in time and none touches the engine. *Grant*, typed 2026-12-24: "Let's implement tooling that will help us".

| Tool | Question it answers | Needs a run? |
|---|---|---|
| `band_map.py` | Which frequencies can travel, at which wavelength, and where are the stopbands? For the electron's wave and for light, on any film of the step in `../film/` | no |
| `analyzer.py` | What comes back from a chain of sections and what gets through, against frequency (S-parameters)? Which tones does it hold, and with what Q? What would a short pulse show? | no |
| `record_reader.py` | Given a time record: its tones, ring-down Q, harmonics, mixing products, drift, and a map of frequency against wavelength | reads a record; makes none |

`figures.py` draws the pictures and `check_tools.py` checks all three against answers known beforehand.

## How to use them

- `python band_map.py four 0.45`: four-port film with 45 per cent of space inside the voxels. A share of 0 means no bend. To save time, add `--part 0 --of 3 --out NAME` and so on, side by side, then `python band_map.py --join NAME`.
- `python analyzer.py examples/trap_between_walls.json`: writes a summary, a picture and a Touchstone file (`.s2p`) that any analyzer software opens. The sections are described at the top of `analyzer.py`.
- `python record_reader.py record.csv --dt 0.1 --drive 0.31 0.34`: a two-tone test. A record in time and place (`.npy`) with `--dx` gives the wave map.

They need numpy and scipy; the band map also scikit-image, the pictures matplotlib, and one check scikit-rf.

## What they rest on

- **Ring-down** uses the repository's own matrix-pencil analyzer, `src/ave/topological/tone_analyzer.py`, and its rule: a tone is kept only if a shorter record and a shifted window give it back.
- **The electron as a line.** The analyzer's *cutoff* section is a line that carries waves only above a set frequency. That is the electron's wave along one direction, with the cutoff in place of its weight. It is a textbook likeness in one dimension, not the surface itself.
- **Light's speed in the band map is set equal to the electron's top speed by hand.** Nothing in the model ties the two.

## Limits

- The band map is good to about 1.5 per cent on its default covering and 0.5 per cent at `--grid 20`. It looks at a set number of the lowest waves; *looked up to* in its output says how high. A stopband means that no wave was found there at any place looked at.
- The analyzer is for small signals. Harmonics and mixing need a record from something that is not linear.
- An FFT cannot tell tones closer than one over the length of the record. The ring-down reader can, when there are few tones and little noise.
- `ping` in the analyzer is the inverse transform of a sweep. It is what a linear chain must do, and no simulation.

## Checks

`python check_tools.py` compares with known answers and writes `checks_reader.json`, `checks_analyzer.json` and `checks_bands.json`. One of them pings a trap with the analyzer and reads the ring with the record reader: both give the same tone and Q.

## Examples

- `examples/trap_between_walls.json`: a stretch with a low cutoff between two walls. It holds a tone inside the walls' stopband with a Q set by how thick the walls are.
- `examples/alternating_sections.json`: unlike sections in turn. The mismatch opens a stopband.
- `examples/bands_four-port_share-0.45.png` and `examples/bands_three-port_matched.png`: two band maps.

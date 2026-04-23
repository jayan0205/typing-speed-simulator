# Typing Simulator v0.1.0 Release Notes

Release date: 2026-04-23

## Highlights
- Built a desktop typing simulator with Python and Tkinter.
- Added configurable typing speed using WPM (default: 75).
- Added file-based input flow: select a text file instead of pasting source text.
- Redesigned layout so the typing output area takes the largest portion of the UI.
- Added realistic human-typing behavior and pacing factors.
- Added one-file Windows executable build via PyInstaller.

## New Features
- Select source content from a .txt file.
- Start, stop, and clear simulation controls.
- Real-time typing progress status.
- Large output area optimized for playback visibility.

## Human Typing Simulation Factors
- Base speed derived from configured WPM.
- Random per-keystroke timing variation.
- In-word rhythm acceleration.
- Repeated-letter speed-up behavior.
- Extra pauses for punctuation and sentence endings.
- Extra pauses on line breaks and paragraph gaps.
- Symbol and bracket typing slowdown.
- Digit typing slowdown.
- Shift-key overhead for uppercase and shift symbols.
- Slight slowdown for far/edge keyboard keys.
- End-of-long-word micro-pause.
- Gradual fatigue slowdown over longer sessions.
- Occasional thinking pauses.
- Low-probability typo + backspace correction behavior.
- Slightly increased typo chance in longer runs.

## Packaging
- Added PyInstaller support for one-file windowed EXE builds.
- Output executable: dist/TypingSimulator.exe

## Included Files
- typing_simulator.py
- typing.txt
- build.bat
- requirements.txt
- TypingSimulator.spec

## Notes
- This is the first tagged release (v0.1.0).
- Intended for functional baseline usage and further tuning.

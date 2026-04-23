# Typing Speed Simulator

A Python desktop application that simulates realistic typing speed based on configurable WPM (Words Per Minute).

## Features

- **Configurable WPM**: Set typing speed from 1 to 300 words per minute (default: 75)
- **Realistic Animation**: Includes natural typing variations and occasional pauses for "thinking"
- **Text Area Input**: Paste any English text (e.g., 1000 words) to simulate typing
- **Real-time Output**: Watch the text appear character by character as if being typed
- **Progress Tracking**: Status bar shows typing progress percentage
- **Start/Stop Controls**: Pause and resume simulations
- **Packageable as EXE**: Use PyInstaller to create a standalone Windows executable

## Installation

### Requirements
- Python 3.8+
- tkinter (usually included with Python)

### Setup

1. Clone or download the project
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Run the Application

```bash
python typing_simulator.py
```

### How to Use

1. **Paste Text**: Enter or paste English text in the "Source Text" area
2. **Set WPM**: Adjust the "WPM (Words Per Minute)" spinner (1-300, default 75)
3. **Start**: Click the "Start" button to begin the typing simulation
4. **Stop**: Click "Stop" to pause the simulation at any time
5. **Clear**: Use "Clear" to reset both input and output areas

## Building as Standalone EXE

### Prerequisites
- Windows operating system
- Python installed

### Build Steps

1. Install PyInstaller:
```bash
pip install pyinstaller
```

2. Build the executable:
```bash
pyinstaller --onefile --windowed --name "TypingSimulator" typing_simulator.py
```

3. The compiled EXE will be in the `dist` folder:
```
dist/TypingSimulator.exe
```

### Advanced Build (with custom icon)

If you have a `.ico` file:
```bash
pyinstaller --onefile --windowed --icon=icon.ico --name "TypingSimulator" typing_simulator.py
```

## How It Works

- **Average Time Per Character**: Calculated as `(60 / (WPM * 6))` seconds
  - Based on average word length of 6 characters (5 letters + 1 space)
  
- **Natural Variations**:
  - ±30% random speed variation per character
  - 2% chance of longer pauses (simulating thinking time)
  
- **Threading**: Uses background threads to prevent UI blocking during typing simulation

## Troubleshooting

### GUI doesn't appear
- Ensure tkinter is installed: `pip install tk`

### EXE build fails
- Check that Python is in your PATH
- Ensure all dependencies are installed
- Try running: `pip install --upgrade pyinstaller`

### Typing animation is too fast/slow
- Adjust the WPM value in the GUI
- Higher WPM = faster typing

## System Requirements

- **OS**: Windows 7 or later
- **RAM**: 256 MB minimum
- **Storage**: ~10 MB for the standalone EXE

## License

Open source - Feel free to modify and distribute.

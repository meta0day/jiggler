# Professional Mouse Jiggler - Advanced Edition

A professional, cross-platform mouse jiggler application that prevents your computer from going idle by simulating mouse movements. Now with **custom movement recording** and **screen-aware movement ranges**!

## NEW in This Version

- **Screen-Aware Movement** - Automatically detects your screen size and allows movements up to half your screen dimensions
- **Custom Movement Recording** - Record your own mouse movements and replay them (Advanced version)
- **Resizable Window** - Drag to resize the application window to your preferred size
- **Three Versions** - Choose between Basic, Tray, or Advanced editions based on your needs

## Features

### Three Application Versions

1. **mouse_jiggler.py** - Basic GUI version
   - All standard movement patterns
   - Screen-aware movement ranges
   - Resizable window

2. **mouse_jiggler_tray.py** - System tray version
   - Everything in Basic, PLUS:
   - System tray integration
   - Minimize to tray
   - Background operation

3. **mouse_jiggler_advanced.py** - Full-featured version (RECOMMENDED)
   - Everything in Tray version, PLUS:
   - **Record your own custom movements**
   - **Save and load custom movement patterns**
   - **Custom Recorded Movement pattern**

### Multiple Movement Patterns

Choose from 11 different movement patterns:

- **Small Jiggle (±1px)** - Minimal, almost invisible movement
- **Medium Jiggle (±5px)** - Subtle movement for most use cases
- **Large Jiggle (±20px)** - More noticeable random movements
- **Circular Motion** - Smooth circular pattern
- **Figure-8 Pattern** - Infinity symbol pattern
- **Random Walk** - Random movement in multiple directions
- **Horizontal Line** - Side-to-side movement
- **Vertical Line** - Up-and-down movement
- **Square Pattern** - Moves in a square shape
- **Invisible** - Returns to start position (most discrete)
- **Custom Recorded Movement** - Replay your recorded mouse movements (Advanced version only)

### Customizable Settings

- **Interval Control** - Set movement frequency from 5 to 300 seconds
- **Movement Range** - Adjust movement size from 5 pixels up to **half your screen size**
- **Screen Detection** - Automatically detects your screen resolution
- **Persistent Configuration** - Settings are automatically saved and restored
- **Real-time Statistics** - Track number of movements and countdown timer

### Custom Movement Recording (Advanced Version)

- **Record Mode** - Capture your own mouse movements in real-time
- **Save Recordings** - Store custom movements with descriptive names
- **Load Recordings** - Retrieve saved movement patterns
- **Playback** - Replay recorded movements at specified intervals

### User Interface Options

- **Resizable Window** - Drag window borders to your preferred size
- **Screen Info Display** - Shows your current screen resolution
- **GUI Application** - Clean, intuitive graphical interface
- **System Tray Integration** - Minimize to tray for background operation
- **Status Indicators** - Visual feedback with color-coded status (Green=Active, Red=Inactive, Blue=Recording)

### Cross-Platform Support

- Windows 10/11
- macOS 10.14+
- Linux (with X11 or Wayland)

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Quick Setup

#### Windows

1. Download or clone this repository
2. Double-click `setup.bat`
3. Wait for installation to complete

#### Mac/Linux

1. Download or clone this repository
2. Open Terminal in the project directory
3. Make the setup script executable:
   ```bash
   chmod +x setup.sh
   ```
4. Run the setup script:
   ```bash
   ./setup.sh
   ```

### Manual Installation

If you prefer to install manually:

```bash
# Create a virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Running the Application

#### Using the Run Scripts (Recommended)

**Windows:**
```bash
run.bat
```

**Mac/Linux:**
```bash
chmod +x run.sh
./run.sh
```

#### Manual Execution

**Basic Version (GUI only):**
```bash
python mouse_jiggler.py
```

**Tray Version (GUI + System Tray):**
```bash
python mouse_jiggler_tray.py
```

**Advanced Version (All features + Recording) - RECOMMENDED:**
```bash
python mouse_jiggler_advanced.py
```

### Using the Application

#### Basic Usage

1. **Launch the application** using one of the methods above
2. **Configure settings:**
   - Select a movement pattern from the dropdown
   - Adjust the interval (time between movements)
   - Set the movement range (now up to half your screen size!)
3. **Click "Start Jiggling"** to begin
4. **Minimize to tray** (if using tray or advanced version) to run in background
5. **Click "Stop"** when you're done

#### Using Custom Movement Recording (Advanced Version Only)

1. **Launch the Advanced version:**
   ```bash
   python mouse_jiggler_advanced.py
   ```

2. **Record your movement:**
   - Click **"Start Recording"**
   - Move your mouse in the pattern you want to save
   - Click **"Stop Recording"** when done
   - You'll see a summary of movements captured

3. **Save your recording:**
   - Enter a name in the "Recording Name" field (e.g., "my_pattern")
   - Click **"Save Recording"**
   - Your pattern is now saved!

4. **Use your recorded pattern:**
   - Enter the recording name and click **"Load Recording"**
   - Select **"Custom Recorded Movement"** from the pattern dropdown
   - Click **"Start Jiggling"** to replay your recorded movements

5. **Recordings are saved to:** `~/.mouse_jiggler_recordings/`

### System Tray Features (Tray and Advanced versions)

The tray and advanced versions include these features:

- **Minimize to Tray** - Keep the app running without cluttering your taskbar
- **Tray Icon Status** - Green when active, red when inactive, blue when recording
- **Tray Menu** - Quick access to Start, Stop, Show, and Quit
- **Background Operation** - Continue jiggling even with window closed
- **Resizable Window** - Drag window edges to your preferred size

## Testing

To verify your installation is correct:

```bash
python test_installation.py
```

This will check that all required dependencies are installed correctly.

To test the new features:

```bash
python test_features.py
```

This will verify screen detection, file structure, and all dependencies.

## Configuration

### Settings Files

Application settings are automatically saved to:
- Windows: `C:\Users\YourUsername\.mouse_jiggler_config.json`
- Mac/Linux: `~/.mouse_jiggler_config.json`

You can manually edit this file if needed, or simply use the GUI to change settings.

### Custom Recordings (Advanced Version)

Custom recorded movements are saved to:
- Windows: `C:\Users\YourUsername\.mouse_jiggler_recordings\`
- Mac/Linux: `~/.mouse_jiggler_recordings/`

Each recording is stored as a JSON file with the name you specified (e.g., `my_pattern.json`).

## Use Cases

- **Presentations** - Keep your screen active during long presentations
- **Remote Work** - Prevent status from going idle during breaks
- **Long Downloads** - Keep computer awake during file transfers
- **Monitoring** - Prevent screen lock while monitoring dashboards
- **Testing** - Test idle-prevention features of other applications

## Troubleshooting

### Application won't start

1. Verify Python installation: `python --version`
2. Check dependencies: `python test_installation.py`
3. Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`

### Mouse movements not working

- **macOS**: You may need to grant Accessibility permissions:
  - System Preferences → Security & Privacy → Privacy → Accessibility
  - Add Terminal or Python to the allowed apps

- **Linux**: Ensure you have the required display server libraries:
  ```bash
  # For X11:
  sudo apt-get install python3-tk python3-dev

  # For Wayland, you may need additional configuration
  ```

### System tray icon not appearing

- **Windows**: Check that system tray icons are enabled in taskbar settings
- **Mac**: The icon should appear in the menu bar
- **Linux**: Ensure your desktop environment supports system tray icons

## Technical Details

### Dependencies

- **pyautogui** - Cross-platform mouse control
- **tkinter** - GUI framework (included with Python)
- **Pillow (PIL)** - Image processing for tray icons
- **pystray** - System tray integration

### Architecture

The application uses a multi-threaded architecture:
- Main thread handles GUI and user interaction
- Background thread executes movement patterns
- System tray runs in a separate thread (Tray and Advanced versions)
- Recording thread captures mouse movements in real-time (Advanced version)

Movement patterns are executed with precise timing and smooth animations to appear natural. Custom recordings include timing information to accurately replay movements.

## Security & Privacy

- **No Network Access** - This application does not connect to the internet
- **No Data Collection** - No telemetry or usage data is collected
- **Local Configuration** - All settings stored locally on your machine
- **Open Source** - All code is available for review

## License

This project is provided as-is for personal and professional use.

## FAQ

**Q: Will this prevent my computer from sleeping?**
A: The jiggler prevents idle detection but won't override sleep settings. You may need to adjust your power settings separately.

**Q: Can I run multiple instances?**
A: Yes, but it's not recommended as they may interfere with each other.

**Q: Does this work with multiple monitors?**
A: Yes, the mouse movements are relative to the current position regardless of monitor setup.

**Q: Will this work on remote desktop connections?**
A: Yes, but you need to run it on the machine where you want the mouse to move.

**Q: Can I make the movements even smaller?**
A: The "invisible" pattern uses minimal movement and returns to the start position.

**Q: Will this drain my battery?**
A: The application uses minimal CPU and battery. The impact is negligible.

**Q: What's the difference between the three versions?**
A: Basic has core features, Tray adds system tray integration, and Advanced adds custom movement recording/playback.

**Q: How large can I make the movement range?**
A: Up to half your screen size! The app automatically detects your screen resolution and sets the maximum accordingly.

**Q: Can I record complex mouse movements?**
A: Yes! Use the Advanced version to record any mouse movement pattern and replay it exactly as you moved it.

**Q: Where are my custom recordings saved?**
A: In `~/.mouse_jiggler_recordings/` as JSON files. You can back them up or share them with others.

**Q: Can I resize the application window?**
A: Yes! All three versions now have resizable windows. Just drag the edges to your preferred size.

## Contributing

Suggestions and improvements are welcome! Feel free to fork and modify for your needs.

## Version History

### Version 2.0 (Advanced Edition)
- **Screen-aware movement ranges** - Automatically detects screen size
- **Custom movement recording** - Record and replay your own patterns
- **Resizable windows** - Drag to resize application window
- **Three application versions** - Basic, Tray, and Advanced
- **Custom Recorded Movement pattern** - 11th movement pattern
- **Improved UI** - Shows screen resolution and max range
- All features from Version 1.0

### Version 1.0
- Initial release
- 10 movement patterns
- Customizable interval and range
- System tray integration
- Cross-platform support
- Persistent configuration

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Run the test script: `python test_installation.py`
3. Verify your Python version is 3.7 or higher

---

**Note**: This software is intended for legitimate use cases where preventing idle status is necessary. Please use responsibly and in accordance with your organization's policies.

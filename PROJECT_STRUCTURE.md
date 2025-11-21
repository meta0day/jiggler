# Project Structure

## Overview

```
jiggler/
├── Core Application Files
│   ├── mouse_jiggler.py          # Basic GUI version
│   └── mouse_jiggler_tray.py     # Advanced version with system tray
│
├── Setup & Installation
│   ├── requirements.txt           # Python dependencies
│   ├── setup.sh                   # Mac/Linux setup script
│   ├── setup.bat                  # Windows setup script
│   └── test_installation.py       # Installation verification
│
├── Run Scripts
│   ├── run.sh                     # Mac/Linux launcher
│   └── run.bat                    # Windows launcher
│
├── Documentation
│   ├── README.md                  # Complete documentation
│   ├── QUICKSTART.md              # Quick start guide
│   ├── FEATURES.md                # Detailed feature list
│   ├── PROJECT_STRUCTURE.md       # This file
│   └── LICENSE                    # MIT License
│
└── Generated Files (not in repo)
    ├── venv/                      # Virtual environment (created by setup)
    ├── __pycache__/               # Python cache files
    └── ~/.mouse_jiggler_config.json  # User configuration
```

## File Descriptions

### Core Applications

#### `mouse_jiggler.py` (14 KB)
**Purpose**: Basic GUI application without system tray support

**Key Features**:
- Clean graphical user interface
- 10 movement patterns
- Customizable interval and range
- Settings persistence
- Movement counter
- Start/Stop controls

**When to use**:
- Simple use cases
- Don't need background operation
- Want minimal dependencies

**Run with**: `python mouse_jiggler.py`

---

#### `mouse_jiggler_tray.py` (18 KB)
**Purpose**: Full-featured application with system tray integration

**Key Features**:
- Everything in basic version
- System tray icon with status colors
- Minimize to tray functionality
- Tray menu for quick access
- Next move countdown timer
- Background operation capability

**When to use**:
- Daily use / all-day operation
- Want to minimize to tray
- Need background operation
- Want quick access from tray

**Run with**: `python mouse_jiggler_tray.py`

---

### Setup & Installation Files

#### `requirements.txt` (49 bytes)
**Purpose**: Lists all Python package dependencies

**Contents**:
```
pyautogui==0.9.54
pillow==10.4.0
pystray==0.19.5
```

**Used by**: Setup scripts and manual installation

---

#### `setup.sh` (1.3 KB)
**Purpose**: Automated setup for Mac/Linux

**What it does**:
1. Checks for Python 3
2. Creates virtual environment
3. Installs dependencies
4. Shows usage instructions

**Run with**: `./setup.sh` or `bash setup.sh`

---

#### `setup.bat` (1.4 KB)
**Purpose**: Automated setup for Windows

**What it does**:
1. Checks for Python
2. Creates virtual environment
3. Installs dependencies
4. Shows usage instructions

**Run with**: Double-click or `setup.bat` in Command Prompt

---

#### `test_installation.py` (1.9 KB)
**Purpose**: Verify all dependencies are correctly installed

**What it tests**:
- Python version (3.7+)
- tkinter (GUI framework)
- pyautogui (mouse control)
- PIL (image processing)
- pystray (system tray)
- Other required modules

**Run with**: `python test_installation.py`

**Output**:
- ✓ marks for successful imports
- ✗ marks for missing dependencies
- Overall pass/fail status

---

### Run Scripts

#### `run.sh` (281 bytes)
**Purpose**: Quick launcher for Mac/Linux

**What it does**:
1. Activates virtual environment
2. Runs advanced version (with tray)
3. Shows error if venv not found

**Run with**: `./run.sh` or `bash run.sh`

---

#### `run.bat` (318 bytes)
**Purpose**: Quick launcher for Windows

**What it does**:
1. Activates virtual environment
2. Runs advanced version (with tray)
3. Shows error if venv not found

**Run with**: Double-click or `run.bat` in Command Prompt

---

### Documentation Files

#### `README.md` (7.2 KB)
**Purpose**: Complete project documentation

**Sections**:
- Features overview
- Installation instructions
- Usage guide
- Troubleshooting
- FAQ
- Technical details
- Security information

**Audience**: All users

---

#### `QUICKSTART.md` (955 bytes)
**Purpose**: Get running in 3 steps

**Sections**:
- Quick installation
- Quick launch
- Recommended settings

**Audience**: Users who want to start immediately

---

#### `FEATURES.md` (5.8 KB)
**Purpose**: Detailed feature documentation

**Sections**:
- Version comparison
- Pattern explanations
- Customization guide
- Use case recommendations
- Troubleshooting tips
- Advanced usage

**Audience**: Users wanting to understand all capabilities

---

#### `PROJECT_STRUCTURE.md` (This file)
**Purpose**: Understand project organization

**Sections**:
- File tree
- Individual file descriptions
- File relationships
- What to modify

**Audience**: Developers and contributors

---

#### `LICENSE` (1.1 KB)
**Purpose**: MIT License for the project

**Permits**:
- Commercial use
- Modification
- Distribution
- Private use

**Requires**:
- License and copyright notice

---

### Generated Files (Not in Repository)

#### `venv/` (Directory)
**Created by**: Setup scripts
**Purpose**: Isolated Python environment
**Size**: ~50-100 MB
**Contains**: Python packages and dependencies
**Note**: Should be in .gitignore

---

#### `__pycache__/` (Directory)
**Created by**: Python runtime
**Purpose**: Compiled bytecode cache
**Contains**: .pyc files
**Note**: Should be in .gitignore

---

#### `~/.mouse_jiggler_config.json` (File)
**Created by**: Application on first run
**Purpose**: Stores user settings
**Location**: User's home directory
**Size**: <1 KB

**Example content**:
```json
{
  "pattern": "small_jiggle",
  "interval": 30,
  "movement_range": 10
}
```

---

## File Dependencies

```
Setup Flow:
setup.sh/setup.bat → requirements.txt → Creates venv/

Run Flow:
run.sh/run.bat → venv/ → mouse_jiggler_tray.py

Application Flow:
mouse_jiggler*.py → ~/.mouse_jiggler_config.json
                  → pyautogui (mouse control)
                  → tkinter (GUI)
                  → pystray (tray icon)
```

## What Files to Modify

### To Change Movement Patterns
Edit: `mouse_jiggler.py` or `mouse_jiggler_tray.py`
Look for: `_execute_pattern()` method
Add: New pattern in `PATTERNS` dictionary and implementation

### To Add Dependencies
Edit: `requirements.txt`
Add: Package name with version
Run: `pip install -r requirements.txt`

### To Customize Setup
Edit: `setup.sh` or `setup.bat`
Modify: Installation steps or messages

### To Change Default Settings
Edit: `mouse_jiggler.py` or `mouse_jiggler_tray.py`
Look for: `__init__` method in `MouseJiggler` class
Modify: Default values for pattern, interval, or range

## File Sizes Summary

| File | Size | Type |
|------|------|------|
| mouse_jiggler.py | 14 KB | Python |
| mouse_jiggler_tray.py | 18 KB | Python |
| test_installation.py | 1.9 KB | Python |
| README.md | 7.2 KB | Markdown |
| FEATURES.md | 5.8 KB | Markdown |
| PROJECT_STRUCTURE.md | This file | Markdown |
| setup.sh | 1.3 KB | Shell |
| setup.bat | 1.4 KB | Batch |
| run.sh | 281 B | Shell |
| run.bat | 318 B | Batch |
| requirements.txt | 49 B | Text |
| LICENSE | 1.1 KB | Text |
| QUICKSTART.md | 955 B | Markdown |
| **Total** | **~52 KB** | All files |

## Getting Started Path

1. **First time user**:
   - Read: QUICKSTART.md
   - Run: setup.sh/setup.bat
   - Run: run.sh/run.bat

2. **Want to understand features**:
   - Read: FEATURES.md
   - Read: README.md (Troubleshooting section)

3. **Developer/Contributor**:
   - Read: PROJECT_STRUCTURE.md (this file)
   - Read: mouse_jiggler.py source code
   - Read: README.md (Technical Details section)

4. **Troubleshooting**:
   - Run: test_installation.py
   - Read: README.md (Troubleshooting section)
   - Read: FEATURES.md (Troubleshooting Guide)

---

For more information, see the main [README.md](README.md)

# Quick Start Guide - Advanced Edition

Get your Mouse Jiggler running in 3 simple steps!

**NEW:** Now with custom movement recording and screen-aware ranges!

## Step 1: Install

### Windows
```bash
setup.bat
```

### Mac/Linux
```bash
chmod +x setup.sh
./setup.sh
```

## Step 2: Run

### Windows
```bash
run.bat
```

### Mac/Linux
```bash
chmod +x run.sh
./run.sh
```

## Step 3: Use

1. Click **"Start Jiggling"**
2. (Optional) Adjust settings if needed
3. (Optional) Click **"Minimize to Tray"** to hide

That's it! Your mouse will now move automatically.

---

## Recommended Settings

### For Presentations
- **Pattern**: Small Jiggle
- **Interval**: 60 seconds
- **Range**: 10 pixels

### For Remote Work
- **Pattern**: Invisible
- **Interval**: 30 seconds
- **Range**: 5 pixels

### For Testing
- **Pattern**: Circular
- **Interval**: 10 seconds
- **Range**: 20 pixels

---

## Bonus: Record Custom Movements (Advanced Version)

The run scripts launch the Advanced version by default!

### Quick Recording:

1. Click **"Start Recording"**
2. Move your mouse in any pattern
3. Click **"Stop Recording"**
4. Enter a name (e.g., "my_pattern")
5. Click **"Save Recording"**
6. Select **"Custom Recorded Movement"** from patterns
7. Click **"Start Jiggling"** to replay!

---

## Application Versions

The default run scripts launch **mouse_jiggler_advanced.py** with all features.

You can also run:
- **Basic**: `python mouse_jiggler.py`
- **Tray**: `python mouse_jiggler_tray.py`
- **Advanced**: `python mouse_jiggler_advanced.py` (has recording)

---

## Need Help?

Run the test script to check your installation:
```bash
python test_installation.py
```

For detailed documentation, see [README.md](README.md)

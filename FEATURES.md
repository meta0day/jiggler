# Mouse Jiggler - Feature Overview

## Two Application Versions

### 1. Basic Version (`mouse_jiggler.py`)
- Clean GUI interface
- All core movement patterns
- Customizable settings
- No system tray integration
- Lightweight and simple

### 2. Advanced Version (`mouse_jiggler_tray.py`)
- Everything in the basic version, PLUS:
- System tray integration
- Minimize to tray functionality
- Background operation
- Tray menu with quick controls
- Status icon (green/red)

## Movement Patterns Explained

### Invisible Patterns (Most Discrete)
1. **Invisible** - Moves 1px and returns immediately
   - Use when: Maximum discretion needed
   - Visibility: Almost completely undetectable

2. **Small Jiggle** - ±1px movement
   - Use when: Want minimal screen disturbance
   - Visibility: Barely noticeable

### Subtle Patterns
3. **Medium Jiggle** - ±5px movement
   - Use when: Standard use, some movement is okay
   - Visibility: Slight movement visible

4. **Horizontal Line** - Side-to-side
   - Use when: Want predictable movement
   - Visibility: Clear but natural

5. **Vertical Line** - Up-and-down
   - Use when: Want predictable movement
   - Visibility: Clear but natural

### Visible Patterns (More Obvious)
6. **Large Jiggle** - ±20px random
   - Use when: Need reliable idle prevention
   - Visibility: Clearly visible

7. **Circular** - Smooth circle
   - Use when: Testing or demonstration
   - Visibility: Very visible, looks intentional

8. **Figure-8** - Infinity pattern
   - Use when: Testing or demonstration
   - Visibility: Very visible, smooth

9. **Square** - Box pattern
   - Use when: Testing or demonstration
   - Visibility: Very visible, geometric

10. **Random Walk** - Multiple random moves
    - Use when: Want natural-looking movement
    - Visibility: Visible, appears organic

## Customization Options

### Interval (5-300 seconds)
- **5-15 seconds**: Aggressive prevention, very frequent
- **30-60 seconds**: Standard use, balanced
- **120-300 seconds**: Minimal interruption, occasional movement

Recommended: 30 seconds for most use cases

### Movement Range (5-100 pixels)
- **5-10 pixels**: Subtle, minimal distraction
- **20-50 pixels**: Standard, clearly visible
- **50-100 pixels**: Large, very obvious

Recommended: 10 pixels for most patterns

## Configuration Persistence

Settings are automatically saved when changed:
- Movement pattern
- Interval
- Movement range

Next time you run the app, your preferences are restored.

## Platform-Specific Features

### Windows
- Full system tray support
- Runs in notification area
- Native Windows look and feel

### macOS
- Menu bar integration
- Accessibility permission handling
- Native Mac appearance

### Linux
- Works with most desktop environments
- X11 and Wayland support
- System tray on compatible DEs

## Security Features

- **No network access** - Completely offline
- **No data collection** - Zero telemetry
- **Local storage only** - Config stays on your machine
- **Open source** - All code visible for audit

## Performance

- **CPU Usage**: <0.1% when idle
- **Memory Usage**: ~20-30 MB
- **Battery Impact**: Negligible
- **Startup Time**: <2 seconds

## Comparison: Basic vs Advanced

| Feature | Basic | Advanced (Tray) |
|---------|-------|-----------------|
| GUI Interface | ✓ | ✓ |
| 10 Movement Patterns | ✓ | ✓ |
| Customizable Settings | ✓ | ✓ |
| Configuration Save | ✓ | ✓ |
| Movement Counter | ✓ | ✓ |
| Next Move Timer | ✗ | ✓ |
| System Tray Icon | ✗ | ✓ |
| Minimize to Tray | ✗ | ✓ |
| Background Operation | ✗ | ✓ |
| Tray Menu | ✗ | ✓ |
| Status Indicator | ✗ | ✓ |

## Recommended Use Cases

### Remote Work
- **Pattern**: Invisible or Small Jiggle
- **Interval**: 30-60 seconds
- **Version**: Advanced (for tray operation)

### Presentations
- **Pattern**: Small or Medium Jiggle
- **Interval**: 60-90 seconds
- **Version**: Basic (don't need tray)

### Monitoring Dashboards
- **Pattern**: Invisible
- **Interval**: 30 seconds
- **Version**: Advanced (minimize to tray)

### Testing/Demonstration
- **Pattern**: Circular or Figure-8
- **Interval**: 10-15 seconds
- **Version**: Basic (want to see it working)

### Long Downloads/Uploads
- **Pattern**: Small Jiggle
- **Interval**: 60 seconds
- **Version**: Advanced (run in background)

## Troubleshooting Guide

### Issue: Mouse movements too noticeable
**Solution**:
- Use "Invisible" or "Small Jiggle" pattern
- Reduce movement range to 5 pixels
- Increase interval to 60+ seconds

### Issue: Not preventing idle status
**Solution**:
- Decrease interval to 30 seconds or less
- Use "Medium Jiggle" or larger pattern
- Increase movement range to 10+ pixels

### Issue: Want to run completely hidden
**Solution**:
- Use advanced version (mouse_jiggler_tray.py)
- Click "Minimize to Tray"
- Use "Invisible" pattern

### Issue: Battery draining on laptop
**Solution**:
- Increase interval to 120+ seconds
- Use "Invisible" pattern (less CPU)
- Close GUI window after starting (tray version)

## Advanced Tips

1. **Dual Monitor Setup**: The jiggler works regardless of monitor layout
2. **High DPI Displays**: Movement range auto-scales appropriately
3. **Virtual Machines**: Run on the host OS for best results
4. **Remote Desktop**: Run on the machine you want to keep active
5. **Keyboard & Mouse**: Your manual movements don't interfere

## Future Enhancement Ideas

Potential features for community contributions:
- Keyboard jiggling (key press simulation)
- Scheduled start/stop times
- Different patterns for different times of day
- Sound notifications
- Statistics tracking over time
- Multiple profile presets

## Getting the Most Out of Mouse Jiggler

**Best Practices:**
1. Start with "Invisible" pattern at 30-second intervals
2. Adjust based on your specific needs
3. Use system tray version for all-day operation
4. Test your settings before relying on them
5. Remember to stop when done to save battery

**What NOT to do:**
1. Don't set interval below 10 seconds (unnecessary)
2. Don't use large movements for daily use (distracting)
3. Don't forget it's running when closing laptop
4. Don't use as replacement for proper break times
5. Don't violate company policies

---

For installation and usage instructions, see [README.md](README.md)

For quick start, see [QUICKSTART.md](QUICKSTART.md)

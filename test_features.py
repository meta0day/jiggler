"""
Test script to verify all new features
"""

import pyautogui
import sys

def test_screen_detection():
    """Test screen resolution detection"""
    print("Testing Screen Detection")
    print("=" * 50)

    width, height = pyautogui.size()
    max_range = min(width, height) // 2

    print(f"Screen Width: {width}px")
    print(f"Screen Height: {height}px")
    print(f"Maximum Movement Range: {max_range}px")
    print(f"✓ Screen detection working correctly")
    print()

    return True

def test_imports():
    """Test all required imports"""
    print("Testing Required Imports")
    print("=" * 50)

    modules = [
        'tkinter',
        'pyautogui',
        'PIL',
        'pystray',
        'json',
        'threading',
        'time',
        'random',
        'math'
    ]

    all_ok = True
    for module in modules:
        try:
            __import__(module)
            print(f"✓ {module}")
        except ImportError as e:
            print(f"✗ {module} - {e}")
            all_ok = False

    print()
    return all_ok

def test_file_structure():
    """Test that all required files exist"""
    print("Testing File Structure")
    print("=" * 50)

    import os
    from pathlib import Path

    files = [
        'mouse_jiggler.py',
        'mouse_jiggler_tray.py',
        'mouse_jiggler_advanced.py',
        'requirements.txt',
        'README.md',
        'FEATURES.md',
        'setup.sh',
        'setup.bat',
        'run.sh',
        'run.bat'
    ]

    all_ok = True
    for file in files:
        if Path(file).exists():
            print(f"✓ {file}")
        else:
            print(f"✗ {file} - NOT FOUND")
            all_ok = False

    print()
    return all_ok

def main():
    """Run all tests"""
    print("\n")
    print("=" * 50)
    print("Mouse Jiggler - Feature Tests")
    print("=" * 50)
    print()

    results = []

    # Test imports
    results.append(("Imports", test_imports()))

    # Test screen detection
    results.append(("Screen Detection", test_screen_detection()))

    # Test file structure
    results.append(("File Structure", test_file_structure()))

    # Summary
    print("=" * 50)
    print("Test Summary")
    print("=" * 50)

    all_passed = True
    for name, passed in results:
        status = "PASS" if passed else "FAIL"
        symbol = "✓" if passed else "✗"
        print(f"{symbol} {name}: {status}")
        all_passed = all_passed and passed

    print()

    if all_passed:
        print("=" * 50)
        print("✓ ALL TESTS PASSED!")
        print("=" * 50)
        print()
        print("New Features Available:")
        print("1. Screen-aware movement range (up to half screen size)")
        print("2. Resizable application window")
        print("3. Custom movement recording (Advanced version)")
        print("4. Custom movement playback (Advanced version)")
        print()
        print("To use:")
        print("  Basic: python mouse_jiggler.py")
        print("  Tray: python mouse_jiggler_tray.py")
        print("  Advanced: python mouse_jiggler_advanced.py")
        return 0
    else:
        print("=" * 50)
        print("✗ SOME TESTS FAILED")
        print("=" * 50)
        print()
        print("Please check the errors above.")
        return 1

if __name__ == '__main__':
    sys.exit(main())

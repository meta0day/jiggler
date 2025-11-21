"""
Test script to verify Mouse Jiggler installation
"""

import sys
import importlib

def test_import(module_name):
    """Test if a module can be imported"""
    try:
        importlib.import_module(module_name)
        print(f"✓ {module_name} - OK")
        return True
    except ImportError as e:
        print(f"✗ {module_name} - FAILED: {e}")
        return False

def main():
    print("=================================")
    print("Mouse Jiggler Installation Test")
    print("=================================")
    print()

    # Test Python version
    print(f"Python version: {sys.version}")
    if sys.version_info < (3, 7):
        print("✗ Python version 3.7 or higher is required")
        return False
    else:
        print("✓ Python version OK")
    print()

    # Test required modules
    print("Testing required modules:")
    all_ok = True
    all_ok &= test_import('tkinter')
    all_ok &= test_import('pyautogui')
    all_ok &= test_import('PIL')
    all_ok &= test_import('pystray')
    all_ok &= test_import('json')
    all_ok &= test_import('threading')

    print()
    if all_ok:
        print("=================================")
        print("✓ All tests passed!")
        print("=================================")
        print()
        print("You can now run the application:")
        print("  python mouse_jiggler.py")
        print("  OR")
        print("  python mouse_jiggler_tray.py")
    else:
        print("=================================")
        print("✗ Some tests failed")
        print("=================================")
        print()
        print("Please run the setup script to install dependencies:")
        print("  Mac/Linux: ./setup.sh")
        print("  Windows: setup.bat")

    return all_ok

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)

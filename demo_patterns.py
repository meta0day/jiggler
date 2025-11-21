"""
Demo script to preview all mouse movement patterns
This script will demonstrate each pattern once
"""

import pyautogui
import time
import math
import random

# Disable fail-safe
pyautogui.FAILSAFE = False

PATTERNS = {
    'small_jiggle': 'Small Jiggle (±1px)',
    'medium_jiggle': 'Medium Jiggle (±5px)',
    'large_jiggle': 'Large Jiggle (±20px)',
    'circular': 'Circular Motion',
    'figure_eight': 'Figure-8 Pattern',
    'random_walk': 'Random Walk',
    'horizontal': 'Horizontal Line',
    'vertical': 'Vertical Line',
    'square': 'Square Pattern',
    'invisible': 'Invisible (return to start)'
}

def execute_pattern(pattern, movement_range=20):
    """Execute a single movement pattern"""

    if pattern == 'small_jiggle':
        pyautogui.moveRel(1, 0, duration=0.1)
        pyautogui.moveRel(-1, 0, duration=0.1)

    elif pattern == 'medium_jiggle':
        pyautogui.moveRel(5, 5, duration=0.2)
        pyautogui.moveRel(-5, -5, duration=0.2)

    elif pattern == 'large_jiggle':
        dx = random.randint(-movement_range, movement_range)
        dy = random.randint(-movement_range, movement_range)
        pyautogui.moveRel(dx, dy, duration=0.3)
        pyautogui.moveRel(-dx, -dy, duration=0.3)

    elif pattern == 'circular':
        radius = movement_range
        steps = 12
        for i in range(steps + 1):
            angle = (2 * math.pi * i) / steps
            x = int(radius * math.cos(angle))
            y = int(radius * math.sin(angle))
            if i == 0:
                pyautogui.moveRel(x, y, duration=0.05)
            else:
                prev_angle = (2 * math.pi * (i - 1)) / steps
                prev_x = int(radius * math.cos(prev_angle))
                prev_y = int(radius * math.sin(prev_angle))
                pyautogui.moveRel(x - prev_x, y - prev_y, duration=0.05)

    elif pattern == 'figure_eight':
        radius = movement_range
        steps = 24
        for i in range(steps + 1):
            t = (2 * math.pi * i) / steps
            x = int(radius * math.sin(t))
            y = int(radius * math.sin(t) * math.cos(t))
            if i == 0:
                pyautogui.moveRel(x, y, duration=0.05)
            else:
                prev_t = (2 * math.pi * (i - 1)) / steps
                prev_x = int(radius * math.sin(prev_t))
                prev_y = int(radius * math.sin(prev_t) * math.cos(prev_t))
                pyautogui.moveRel(x - prev_x, y - prev_y, duration=0.05)

    elif pattern == 'random_walk':
        for _ in range(5):
            dx = random.randint(-movement_range // 2, movement_range // 2)
            dy = random.randint(-movement_range // 2, movement_range // 2)
            pyautogui.moveRel(dx, dy, duration=0.1)

    elif pattern == 'horizontal':
        pyautogui.moveRel(movement_range, 0, duration=0.2)
        pyautogui.moveRel(-movement_range, 0, duration=0.2)

    elif pattern == 'vertical':
        pyautogui.moveRel(0, movement_range, duration=0.2)
        pyautogui.moveRel(0, -movement_range, duration=0.2)

    elif pattern == 'square':
        side = movement_range
        pyautogui.moveRel(side, 0, duration=0.1)
        pyautogui.moveRel(0, side, duration=0.1)
        pyautogui.moveRel(-side, 0, duration=0.1)
        pyautogui.moveRel(0, -side, duration=0.1)

    elif pattern == 'invisible':
        pyautogui.moveRel(1, 1, duration=0.05)
        pyautogui.moveRel(-1, -1, duration=0.05)

def main():
    """Demo all patterns"""
    print("=" * 60)
    print("Mouse Jiggler - Pattern Demonstration")
    print("=" * 60)
    print()
    print("This script will demonstrate each movement pattern.")
    print("Watch your mouse cursor to see how each pattern moves.")
    print()
    print("Starting in 5 seconds...")
    print("(Move mouse to top-left corner to abort)")
    print()

    time.sleep(5)

    for i, (pattern_id, pattern_name) in enumerate(PATTERNS.items(), 1):
        print(f"[{i}/10] Demonstrating: {pattern_name}")

        try:
            execute_pattern(pattern_id, movement_range=30)
            time.sleep(2)
        except pyautogui.FailSafeException:
            print("\nDemo aborted by user (mouse in corner)")
            break
        except Exception as e:
            print(f"Error: {e}")

    print()
    print("=" * 60)
    print("Demo Complete!")
    print("=" * 60)
    print()
    print("To use the full application, run:")
    print("  python mouse_jiggler.py")
    print("  OR")
    print("  python mouse_jiggler_tray.py")

if __name__ == '__main__':
    main()

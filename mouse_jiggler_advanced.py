"""
Professional Mouse Jiggler Application - Advanced Edition
Features: Screen-aware movement, Custom recording, Resizable UI, System Tray
Cross-platform support for Windows and Mac
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import pyautogui
import threading
import time
import random
import math
import json
import os
from pathlib import Path
from datetime import datetime
from PIL import Image, ImageDraw
import pystray

# Disable pyautogui fail-safe for smooth operation
pyautogui.FAILSAFE = False


class MouseJiggler:
    """Core mouse jiggler functionality with recording support"""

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
        'invisible': 'Invisible (return to start)',
        'custom_recorded': 'Custom Recorded Movement'
    }

    def __init__(self):
        self.running = False
        self.thread = None
        self.pattern = 'small_jiggle'
        self.interval = 30  # seconds
        self.movement_range = 10  # pixels
        self.start_position = None
        self.move_count = 0
        self.last_move_time = None

        # Screen resolution detection
        self.screen_width, self.screen_height = pyautogui.size()
        self.max_movement_range = min(self.screen_width, self.screen_height) // 2

        # Recording feature
        self.recording = False
        self.recorded_movements = []
        self.recording_thread = None
        self.recording_start_pos = None

    def start(self):
        """Start the jiggler"""
        if not self.running:
            self.running = True
            self.move_count = 0
            self.start_position = pyautogui.position()
            self.last_move_time = time.time()
            self.thread = threading.Thread(target=self._jiggle_loop, daemon=True)
            self.thread.start()
            return True
        return False

    def stop(self):
        """Stop the jiggler"""
        if self.running:
            self.running = False
            if self.thread:
                self.thread.join(timeout=2)
            return True
        return False

    def start_recording(self):
        """Start recording mouse movements"""
        if not self.recording:
            self.recording = True
            self.recorded_movements = []
            self.recording_start_pos = pyautogui.position()
            self.recording_thread = threading.Thread(target=self._record_loop, daemon=True)
            self.recording_thread.start()
            return True
        return False

    def stop_recording(self):
        """Stop recording mouse movements"""
        if self.recording:
            self.recording = False
            if self.recording_thread:
                self.recording_thread.join(timeout=2)
            return True
        return False

    def _record_loop(self):
        """Record mouse movements"""
        last_pos = self.recording_start_pos
        start_time = time.time()

        while self.recording:
            try:
                current_pos = pyautogui.position()
                current_time = time.time()

                # Only record if mouse has moved
                if current_pos != last_pos:
                    delta_x = current_pos[0] - self.recording_start_pos[0]
                    delta_y = current_pos[1] - self.recording_start_pos[1]
                    time_offset = current_time - start_time

                    self.recorded_movements.append({
                        'delta_x': delta_x,
                        'delta_y': delta_y,
                        'time': time_offset
                    })

                    last_pos = current_pos

                time.sleep(0.05)  # 20 Hz sampling rate

            except Exception as e:
                print(f"Error in recording loop: {e}")
                break

    def save_recording(self, filepath):
        """Save recorded movements to file"""
        try:
            data = {
                'movements': self.recorded_movements,
                'duration': self.recorded_movements[-1]['time'] if self.recorded_movements else 0,
                'count': len(self.recorded_movements)
            }
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving recording: {e}")
            return False

    def load_recording(self, filepath):
        """Load recorded movements from file"""
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
                self.recorded_movements = data.get('movements', [])
            return True
        except Exception as e:
            print(f"Error loading recording: {e}")
            return False

    def get_time_until_next_move(self):
        """Get seconds until next move"""
        if not self.running or self.last_move_time is None:
            return None
        elapsed = time.time() - self.last_move_time
        remaining = max(0, self.interval - elapsed)
        return remaining

    def _jiggle_loop(self):
        """Main loop for jiggling"""
        while self.running:
            try:
                self._execute_pattern()
                self.move_count += 1
                self.last_move_time = time.time()
                time.sleep(self.interval)
            except Exception as e:
                print(f"Error in jiggle loop: {e}")

    def _execute_pattern(self):
        """Execute the selected movement pattern"""
        current_pos = pyautogui.position()

        if self.pattern == 'small_jiggle':
            pyautogui.moveRel(1, 0, duration=0.1)
            pyautogui.moveRel(-1, 0, duration=0.1)

        elif self.pattern == 'medium_jiggle':
            pyautogui.moveRel(5, 5, duration=0.2)
            pyautogui.moveRel(-5, -5, duration=0.2)

        elif self.pattern == 'large_jiggle':
            dx = random.randint(-self.movement_range, self.movement_range)
            dy = random.randint(-self.movement_range, self.movement_range)
            pyautogui.moveRel(dx, dy, duration=0.3)
            pyautogui.moveRel(-dx, -dy, duration=0.3)

        elif self.pattern == 'circular':
            radius = self.movement_range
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

        elif self.pattern == 'figure_eight':
            radius = self.movement_range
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

        elif self.pattern == 'random_walk':
            for _ in range(5):
                dx = random.randint(-self.movement_range // 2, self.movement_range // 2)
                dy = random.randint(-self.movement_range // 2, self.movement_range // 2)
                pyautogui.moveRel(dx, dy, duration=0.1)

        elif self.pattern == 'horizontal':
            pyautogui.moveRel(self.movement_range, 0, duration=0.2)
            pyautogui.moveRel(-self.movement_range, 0, duration=0.2)

        elif self.pattern == 'vertical':
            pyautogui.moveRel(0, self.movement_range, duration=0.2)
            pyautogui.moveRel(0, -self.movement_range, duration=0.2)

        elif self.pattern == 'square':
            side = self.movement_range
            pyautogui.moveRel(side, 0, duration=0.1)
            pyautogui.moveRel(0, side, duration=0.1)
            pyautogui.moveRel(-side, 0, duration=0.1)
            pyautogui.moveRel(0, -side, duration=0.1)

        elif self.pattern == 'invisible':
            pyautogui.moveRel(1, 1, duration=0.05)
            pyautogui.moveRel(-1, -1, duration=0.05)

        elif self.pattern == 'custom_recorded':
            self._execute_custom_recording()

    def _execute_custom_recording(self):
        """Execute custom recorded movement"""
        if not self.recorded_movements:
            # Fallback to small jiggle if no recording
            pyautogui.moveRel(1, 0, duration=0.1)
            pyautogui.moveRel(-1, 0, duration=0.1)
            return

        start_pos = pyautogui.position()
        start_time = time.time()

        for movement in self.recorded_movements:
            if not self.running:
                break

            # Calculate target position relative to start
            target_x = start_pos[0] + movement['delta_x']
            target_y = start_pos[1] + movement['delta_y']

            # Ensure we stay within screen bounds
            target_x = max(0, min(self.screen_width - 1, target_x))
            target_y = max(0, min(self.screen_height - 1, target_y))

            # Move to position
            pyautogui.moveTo(target_x, target_y, duration=0.05)

            # Wait for the time offset if needed
            elapsed = time.time() - start_time
            if movement['time'] > elapsed:
                time.sleep(movement['time'] - elapsed)

        # Return to start position
        pyautogui.moveTo(start_pos[0], start_pos[1], duration=0.2)


class JigglerGUI:
    """GUI for the Mouse Jiggler application with recording features"""

    def __init__(self, root):
        self.root = root
        self.root.title("Professional Mouse Jiggler - Advanced Edition")
        self.root.geometry("650x800")
        self.root.minsize(600, 700)  # Set minimum size but allow resizing

        self.jiggler = MouseJiggler()
        self.config_file = Path.home() / '.mouse_jiggler_config.json'
        self.recordings_dir = Path.home() / '.mouse_jiggler_recordings'
        self.recordings_dir.mkdir(exist_ok=True)
        self.tray_icon = None

        # Load saved configuration
        self.load_config()

        # Setup GUI
        self.setup_gui()

        # Start update loop
        self.update_status()

        # Handle window closing
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        # Setup system tray
        self.setup_tray()

    def create_icon_image(self, color='gray'):
        """Create icon image for system tray"""
        image = Image.new('RGB', (64, 64), color='white')
        draw = ImageDraw.Draw(image)

        if color == 'green':
            fill_color = (0, 200, 0)
        elif color == 'red':
            fill_color = (200, 0, 0)
        elif color == 'blue':
            fill_color = (0, 0, 200)
        else:
            fill_color = (128, 128, 128)

        draw.ellipse([8, 8, 56, 56], fill=fill_color, outline=(0, 0, 0), width=2)
        return image

    def setup_tray(self):
        """Setup system tray icon"""
        icon_image = self.create_icon_image()

        menu = pystray.Menu(
            pystray.MenuItem('Show', self.show_window, default=True),
            pystray.MenuItem('Start', self.tray_start, enabled=lambda item: not self.jiggler.running),
            pystray.MenuItem('Stop', self.tray_stop, enabled=lambda item: self.jiggler.running),
            pystray.MenuItem('Quit', self.quit_app)
        )

        self.tray_icon = pystray.Icon('mouse_jiggler', icon_image, 'Mouse Jiggler - Inactive', menu)
        threading.Thread(target=self.tray_icon.run, daemon=True).start()

    def update_tray_icon(self):
        """Update tray icon based on status"""
        if self.tray_icon:
            if self.jiggler.recording:
                self.tray_icon.icon = self.create_icon_image('blue')
                self.tray_icon.title = 'Mouse Jiggler - Recording'
            elif self.jiggler.running:
                self.tray_icon.icon = self.create_icon_image('green')
                self.tray_icon.title = 'Mouse Jiggler - Active'
            else:
                self.tray_icon.icon = self.create_icon_image('red')
                self.tray_icon.title = 'Mouse Jiggler - Inactive'

    def show_window(self, icon=None, item=None):
        """Show the main window"""
        self.root.deiconify()
        self.root.lift()
        self.root.focus_force()

    def hide_window(self):
        """Hide the main window to tray"""
        self.root.withdraw()

    def tray_start(self, icon=None, item=None):
        """Start from tray"""
        self.start_jiggling()

    def tray_stop(self, icon=None, item=None):
        """Stop from tray"""
        self.stop_jiggling()

    def quit_app(self, icon=None, item=None):
        """Quit the application"""
        self.jiggler.stop()
        self.jiggler.stop_recording()
        if self.tray_icon:
            self.tray_icon.stop()
        self.root.quit()

    def setup_gui(self):
        """Setup the GUI components"""
        # Style configuration
        style = ttk.Style()
        style.theme_use('clam')

        # Create a main frame with scrollbar support
        main_canvas = tk.Canvas(self.root)
        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=main_canvas.yview)
        scrollable_frame = ttk.Frame(main_canvas, padding="20")

        scrollable_frame.bind(
            "<Configure>",
            lambda e: main_canvas.configure(scrollregion=main_canvas.bbox("all"))
        )

        main_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        main_canvas.configure(yscrollcommand=scrollbar.set)

        # Pack canvas and scrollbar
        main_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Title
        title_label = ttk.Label(scrollable_frame, text="Mouse Jiggler - Advanced",
                               font=('Arial', 24, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))

        # Screen info
        screen_info = ttk.Label(scrollable_frame,
                               text=f"Screen: {self.jiggler.screen_width}x{self.jiggler.screen_height}",
                               font=('Arial', 10))
        screen_info.grid(row=1, column=0, columnspan=2, pady=(0, 20))

        # Status frame
        status_frame = ttk.LabelFrame(scrollable_frame, text="Status", padding="10")
        status_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))

        self.status_label = ttk.Label(status_frame, text="Inactive",
                                     font=('Arial', 14, 'bold'),
                                     foreground='red')
        self.status_label.grid(row=0, column=0, pady=5)

        self.move_count_label = ttk.Label(status_frame, text="Movements: 0")
        self.move_count_label.grid(row=1, column=0, pady=5)

        self.next_move_label = ttk.Label(status_frame, text="Next move: --")
        self.next_move_label.grid(row=2, column=0, pady=5)

        # Control buttons
        button_frame = ttk.Frame(scrollable_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=(0, 15))

        self.start_button = ttk.Button(button_frame, text="Start Jiggling",
                                       command=self.start_jiggling, width=15)
        self.start_button.grid(row=0, column=0, padx=5)

        self.stop_button = ttk.Button(button_frame, text="Stop",
                                     command=self.stop_jiggling, width=15,
                                     state='disabled')
        self.stop_button.grid(row=0, column=1, padx=5)

        self.minimize_button = ttk.Button(button_frame, text="Minimize to Tray",
                                         command=self.hide_window, width=15)
        self.minimize_button.grid(row=1, column=0, columnspan=2, pady=(10, 0))

        # Settings frame
        settings_frame = ttk.LabelFrame(scrollable_frame, text="Settings", padding="10")
        settings_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))

        # Movement pattern
        ttk.Label(settings_frame, text="Movement Pattern:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.pattern_var = tk.StringVar(value=self.jiggler.pattern)
        pattern_combo = ttk.Combobox(settings_frame, textvariable=self.pattern_var,
                                    values=list(MouseJiggler.PATTERNS.keys()),
                                    state='readonly', width=30)
        pattern_combo.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        pattern_combo.bind('<<ComboboxSelected>>', self.on_pattern_change)

        # Pattern description
        self.pattern_desc_label = ttk.Label(settings_frame,
                                           text=MouseJiggler.PATTERNS[self.jiggler.pattern],
                                           font=('Arial', 9, 'italic'))
        self.pattern_desc_label.grid(row=1, column=1, sticky=tk.W, pady=(0, 10), padx=(10, 0))

        # Interval
        ttk.Label(settings_frame, text="Interval (seconds):").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.interval_var = tk.IntVar(value=self.jiggler.interval)
        interval_spinbox = ttk.Spinbox(settings_frame, from_=5, to=300,
                                      textvariable=self.interval_var, width=30)
        interval_spinbox.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        interval_spinbox.bind('<FocusOut>', self.on_interval_change)
        interval_spinbox.bind('<Return>', self.on_interval_change)

        # Movement range with screen-aware limits
        ttk.Label(settings_frame, text="Movement Range (pixels):").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.range_var = tk.IntVar(value=self.jiggler.movement_range)
        range_spinbox = ttk.Spinbox(settings_frame, from_=5, to=self.jiggler.max_movement_range,
                                   textvariable=self.range_var, width=30)
        range_spinbox.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        range_spinbox.bind('<FocusOut>', self.on_range_change)
        range_spinbox.bind('<Return>', self.on_range_change)

        range_info = ttk.Label(settings_frame,
                              text=f"Max range: {self.jiggler.max_movement_range}px (based on screen size)",
                              font=('Arial', 8, 'italic'))
        range_info.grid(row=4, column=1, sticky=tk.W, pady=(0, 5), padx=(10, 0))

        # Recording frame
        recording_frame = ttk.LabelFrame(scrollable_frame, text="Custom Movement Recording", padding="10")
        recording_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))

        self.recording_status_label = ttk.Label(recording_frame, text="Not recording",
                                               font=('Arial', 10))
        self.recording_status_label.grid(row=0, column=0, columnspan=3, pady=5)

        rec_button_frame = ttk.Frame(recording_frame)
        rec_button_frame.grid(row=1, column=0, columnspan=3, pady=5)

        self.record_start_button = ttk.Button(rec_button_frame, text="Start Recording",
                                             command=self.start_recording, width=15)
        self.record_start_button.grid(row=0, column=0, padx=5)

        self.record_stop_button = ttk.Button(rec_button_frame, text="Stop Recording",
                                            command=self.stop_recording, width=15,
                                            state='disabled')
        self.record_stop_button.grid(row=0, column=1, padx=5)

        ttk.Label(recording_frame, text="Recording Name:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.recording_name_var = tk.StringVar(value="my_recording")
        recording_name_entry = ttk.Entry(recording_frame, textvariable=self.recording_name_var, width=30)
        recording_name_entry.grid(row=2, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=5)

        save_load_frame = ttk.Frame(recording_frame)
        save_load_frame.grid(row=3, column=0, columnspan=3, pady=5)

        self.save_recording_button = ttk.Button(save_load_frame, text="Save Recording",
                                               command=self.save_recording, width=15)
        self.save_recording_button.grid(row=0, column=0, padx=5)

        self.load_recording_button = ttk.Button(save_load_frame, text="Load Recording",
                                               command=self.load_recording, width=15)
        self.load_recording_button.grid(row=0, column=1, padx=5)

        # Recording info
        self.recording_info_label = ttk.Label(recording_frame, text="No recording loaded",
                                             font=('Arial', 9, 'italic'))
        self.recording_info_label.grid(row=4, column=0, columnspan=3, pady=5)

        # Info frame
        info_frame = ttk.LabelFrame(scrollable_frame, text="Information", padding="10")
        info_frame.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E))

        info_text = (
            "Advanced Features:\n"
            "• Screen-aware movement ranges up to half your screen size\n"
            "• Record your own custom mouse movements\n"
            "• Save and load custom movement patterns\n"
            "• Resizable window for your convenience\n"
            "• All settings automatically saved\n\n"
            "To record: Click 'Start Recording', move your mouse,\n"
            "then 'Stop Recording' and 'Save Recording'"
        )
        info_label = ttk.Label(info_frame, text=info_text, justify=tk.LEFT)
        info_label.grid(row=0, column=0)

        # Configure grid weights for resizing
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        scrollable_frame.columnconfigure(1, weight=1)

    def start_jiggling(self):
        """Start the jiggler"""
        if self.jiggler.pattern == 'custom_recorded' and not self.jiggler.recorded_movements:
            messagebox.showwarning("No Recording",
                                  "Please load or record a custom movement first!")
            return

        if self.jiggler.start():
            self.start_button.config(state='disabled')
            self.stop_button.config(state='normal')
            self.status_label.config(text="Active", foreground='green')
            self.update_tray_icon()
            self.save_config()

    def stop_jiggling(self):
        """Stop the jiggler"""
        if self.jiggler.stop():
            self.start_button.config(state='normal')
            self.stop_button.config(state='disabled')
            self.status_label.config(text="Inactive", foreground='red')
            self.next_move_label.config(text="Next move: --")
            self.update_tray_icon()

    def start_recording(self):
        """Start recording mouse movements"""
        if self.jiggler.running:
            messagebox.showwarning("Stop Jiggling First",
                                  "Please stop the jiggler before recording.")
            return

        if self.jiggler.start_recording():
            self.record_start_button.config(state='disabled')
            self.record_stop_button.config(state='normal')
            self.recording_status_label.config(text="Recording... Move your mouse!",
                                              foreground='blue')
            self.update_tray_icon()

    def stop_recording(self):
        """Stop recording mouse movements"""
        if self.jiggler.stop_recording():
            self.record_start_button.config(state='normal')
            self.record_stop_button.config(state='disabled')
            self.recording_status_label.config(text="Recording stopped", foreground='green')

            count = len(self.jiggler.recorded_movements)
            if count > 0:
                duration = self.jiggler.recorded_movements[-1]['time']
                self.recording_info_label.config(
                    text=f"Recorded: {count} movements over {duration:.1f} seconds")
                messagebox.showinfo("Recording Complete",
                                   f"Recorded {count} movements over {duration:.1f} seconds.\n"
                                   "Click 'Save Recording' to save it.")
            else:
                self.recording_info_label.config(text="No movements recorded")
                messagebox.showwarning("No Movement",
                                      "No mouse movements were detected during recording.")

            self.update_tray_icon()

    def save_recording(self):
        """Save the current recording"""
        if not self.jiggler.recorded_movements:
            messagebox.showwarning("No Recording", "No recording to save!")
            return

        name = self.recording_name_var.get().strip()
        if not name:
            messagebox.showwarning("Invalid Name", "Please enter a recording name!")
            return

        filepath = self.recordings_dir / f"{name}.json"
        if self.jiggler.save_recording(filepath):
            messagebox.showinfo("Saved", f"Recording saved as '{name}'")
        else:
            messagebox.showerror("Error", "Failed to save recording!")

    def load_recording(self):
        """Load a saved recording"""
        name = self.recording_name_var.get().strip()
        if not name:
            messagebox.showwarning("Invalid Name", "Please enter a recording name!")
            return

        filepath = self.recordings_dir / f"{name}.json"
        if not filepath.exists():
            messagebox.showerror("Not Found", f"Recording '{name}' not found!")
            return

        if self.jiggler.load_recording(filepath):
            count = len(self.jiggler.recorded_movements)
            if count > 0:
                duration = self.jiggler.recorded_movements[-1]['time']
                self.recording_info_label.config(
                    text=f"Loaded: {count} movements over {duration:.1f} seconds")
                messagebox.showinfo("Loaded",
                                   f"Recording '{name}' loaded successfully!\n"
                                   f"{count} movements over {duration:.1f} seconds.\n\n"
                                   "Set pattern to 'Custom Recorded Movement' to use it.")
            else:
                messagebox.showwarning("Empty Recording", "Loaded recording is empty!")
        else:
            messagebox.showerror("Error", "Failed to load recording!")

    def on_pattern_change(self, event=None):
        """Handle pattern change"""
        self.jiggler.pattern = self.pattern_var.get()
        self.pattern_desc_label.config(text=MouseJiggler.PATTERNS[self.jiggler.pattern])
        self.save_config()

    def on_interval_change(self, event=None):
        """Handle interval change"""
        try:
            interval = self.interval_var.get()
            if 5 <= interval <= 300:
                self.jiggler.interval = interval
                self.save_config()
        except:
            pass

    def on_range_change(self, event=None):
        """Handle range change"""
        try:
            range_val = self.range_var.get()
            if 5 <= range_val <= self.jiggler.max_movement_range:
                self.jiggler.movement_range = range_val
                self.save_config()
        except:
            pass

    def update_status(self):
        """Update status labels"""
        if self.jiggler.running:
            self.move_count_label.config(text=f"Movements: {self.jiggler.move_count}")
            time_remaining = self.jiggler.get_time_until_next_move()
            if time_remaining is not None:
                self.next_move_label.config(text=f"Next move: {int(time_remaining)}s")

        if self.jiggler.recording:
            count = len(self.jiggler.recorded_movements)
            self.recording_status_label.config(
                text=f"Recording... {count} movements captured", foreground='blue')

        self.root.after(1000, self.update_status)

    def save_config(self):
        """Save configuration to file"""
        config = {
            'pattern': self.jiggler.pattern,
            'interval': self.jiggler.interval,
            'movement_range': self.jiggler.movement_range
        }
        try:
            with open(self.config_file, 'w') as f:
                json.dump(config, f)
        except Exception as e:
            print(f"Error saving config: {e}")

    def load_config(self):
        """Load configuration from file"""
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                    self.jiggler.pattern = config.get('pattern', 'small_jiggle')
                    self.jiggler.interval = config.get('interval', 30)
                    self.jiggler.movement_range = config.get('movement_range', 10)
        except Exception as e:
            print(f"Error loading config: {e}")

    def on_closing(self):
        """Handle window closing"""
        if messagebox.askyesno("Minimize to Tray", "Minimize to system tray instead of closing?"):
            self.hide_window()
        else:
            self.quit_app()


def main():
    """Main entry point"""
    root = tk.Tk()
    app = JigglerGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()

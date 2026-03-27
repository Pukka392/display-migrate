import keyboard
import win32gui
import win32con
import win32api
import ctypes
import time
import sys
from PIL import Image, ImageDraw
import pystray

# --- SINGLE INSTANCE CHECK ---
# This creates a unique 'Global' ID for your app. 
# If a second copy tries to start, it will see this ID already exists and exit.
def ensure_single_instance():
    mutex_name = "Global\\DisplayMigrate_Unique_Mutex_ID"
    # CreateMutex returns a handle and an error code
    mutex = ctypes.windll.kernel32.CreateMutexW(None, False, mutex_name)
    last_error = ctypes.windll.kernel32.GetLastError()
    
    if last_error == 183: # ERROR_ALREADY_EXISTS
        # Logic to exit if already running
        sys.exit(0)
    return mutex

# Keep a reference to the mutex so it doesn't get garbage collected
_app_mutex = ensure_single_instance()

# 1. FORCE DPI AWARENESS
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    ctypes.windll.user32.SetProcessDPIAware()

is_on_primary = True
tray_icon = None

def get_monitor_info():
    monitors = []
    for h_mon in win32api.EnumDisplayMonitors():
        info = win32api.GetMonitorInfo(h_mon[0])
        work = info['Work']
        monitors.append({
            "left": work[0], "top": work[1],
            "w": work[2] - work[0], "h": work[3] - work[1]
        })
    return monitors

def create_icon_image(is_primary):
    width, height = 64, 64
    bg_color = (30, 144, 255) if is_primary else (255, 69, 0)
    image = Image.new('RGB', (width, height), bg_color)
    dc = ImageDraw.Draw(image)
    dc.rectangle((width // 4, height // 4, width * 3 // 4, height * 3 // 4), fill=(255, 255, 255))
    return image

def migrate(icon=None, item=None):
    global is_on_primary, tray_icon
    monitors = get_monitor_info()
    if len(monitors) < 2: return

    m1 = next(m for m in monitors if m['left'] == 0)
    m2 = next(m for m in monitors if m != m1)

    src, dst = (m2, m1) if not is_on_primary else (m1, m2)
    is_on_primary = not is_on_primary

    def handler(hwnd, _):
        if win32gui.IsWindowVisible(hwnd) and win32gui.GetWindowText(hwnd):
            if win32gui.GetClassName(hwnd) in ["Shell_TrayWnd", "Progman", "WorkerW"]:
                return

            rect = win32gui.GetWindowRect(hwnd)
            w, h = rect[2] - rect[0], rect[3] - rect[1]
            
            rel_x = (rect[0] - src['left']) / src['w']
            rel_y = (rect[1] - src['top']) / src['h']

            new_w = min(w, dst['w'])
            new_h = int(h * (dst['h'] / src['h']))
            
            new_x = dst['left'] + int(rel_x * dst['w'])
            new_y = dst['top'] + int(rel_y * dst['h'])

            # Bounds clamping
            new_x = max(dst['left'], min(new_x, (dst['left'] + dst['w']) - new_w))
            new_y = max(dst['top'], min(new_y, (dst['top'] + dst['h']) - new_h))

            win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
            win32gui.SetWindowPos(hwnd, win32con.HWND_TOP, new_x, new_y, new_w, new_h, win32con.SWP_SHOWWINDOW)

    win32gui.EnumWindows(handler, None)
    if tray_icon:
        tray_icon.icon = create_icon_image(is_on_primary)

def setup_tray():
    global tray_icon
    menu = pystray.Menu(
        pystray.MenuItem("Migrate Windows", migrate),
        pystray.MenuItem("Exit", lambda i, n: i.stop())
    )
    tray_icon = pystray.Icon("DisplayWatcher", create_icon_image(is_on_primary), "Display Migrate", menu)
    keyboard.add_hotkey('ctrl+alt+m', migrate)
    tray_icon.run()

if __name__ == "__main__":
    setup_tray()
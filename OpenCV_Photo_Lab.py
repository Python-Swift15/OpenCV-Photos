#!/usr/bin/env python3
"""OpenCV Photo Lab — interactive Mac Terminal edition."""
from pathlib import Path
import sys
import cv2

try:
    import tkinter as tk
    from tkinter import filedialog
except ImportError:
    tk = None
    filedialog = None

BOLD = '\033[1m'
CYAN = '\033[96m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
RESET = '\033[0m'


def choose_file():
    """Open a macOS file dialog, falling back to a pasted path."""
    if sys.platform == 'darwin':
        import subprocess
        try:
            script = 'POSIX path of (choose file with prompt "Select a JPG or PNG photo" of type {"public.jpeg", "public.png"})'
            response = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
            if response.returncode == 0 and response.stdout.strip():
                return Path(response.stdout.strip())
            if 'User canceled' in response.stderr:
                print('No file selected.')
                return None
        except Exception as exc:
            print(f'Finder file picker unavailable: {exc}')
    if filedialog is not None and sys.platform != 'darwin':
        root = None
        try:
            root = tk.Tk()
            root.withdraw()
            root.attributes('-topmost', True)
            filename = filedialog.askopenfilename(
                parent=root, title='Choose a JPEG or PNG photo',
                filetypes=[('Images', '*.jpg *.jpeg *.png'), ('All files', '*.*')])
            if filename:
                return Path(filename)
            print('No file selected.')
        except Exception as exc:
            print(f'File picker unavailable ({exc}). You can paste a file path instead.')
        finally:
            if root is not None:
                try:
                    root.destroy()
                except Exception:
                    pass
    path = input('Drag a JPG/PNG into Terminal and press Enter (blank to cancel): ').strip().strip('"\'')
    return Path(path).expanduser() if path else None


def load_photo():
    path = choose_file()
    if path is None:
        return None, None
    if path.suffix.lower() not in ('.jpg', '.jpeg', '.png'):
        print('Please choose a .jpg, .jpeg or .png image.')
        return None, None
    photo = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if photo is None:
        print('OpenCV could not read this image. Check the file and try again.')
        return None, None
    height, width = photo.shape[:2]
    # Match the original notebook's 600-pixel working width, but don't upscale.
    new_width = min(600, width)
    photo = cv2.resize(photo, (new_width, max(1, round(height * new_width / width))))
    print(f'{GREEN}Loaded:{RESET} {path.name}  |  {width}×{height} pixels')
    return photo, path


def show(title, picture):
    """Display a result using the macOS Preview app (no OpenCV GUI required)."""
    import subprocess
    import tempfile
    with tempfile.NamedTemporaryFile(prefix='opencv_photo_lab_', suffix='.png', delete=False) as tmp:
        name = tmp.name
    cv2.imwrite(name, picture)
    try:
        if sys.platform == 'darwin':
            subprocess.Popen(['open', '-a', 'Preview', name])
        else:
            cv2.imshow(title, picture)
            cv2.waitKey(1)
            print('Image opened in a separate window.')
        print(f'Opened result: {title}')
    except Exception as exc:
        print(f'Could not open preview: {exc}\nImage saved temporarily at {name}')
    return name


def find_objects(mask, min_area):
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return sorted([c for c in contours if cv2.contourArea(c) >= min_area], key=lambda c: cv2.boundingRect(c)[0])


def labelled_box(image, contour, label):
    x, y, width, height = cv2.boundingRect(contour)
    green = (0, 255, 0)
    cv2.rectangle(image, (x, y), (x + width - 1, y + height - 1), green, 2)
    label_y = y - 5 if y >= 23 else min(y + 20, image.shape[0] - 1)
    cv2.putText(image, label, (x, label_y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, green, 2)


def get_int(prompt, default, low=0, high=100000):
    response = input(f'{prompt} [{default}]: ').strip()
    try:
        value = int(response) if response else default
        if low <= value <= high:
            return value
    except ValueError:
        pass
    print('Invalid setting; using the default.')
    return default


def bright_objects(photo):
    bright = get_int('Brightness threshold (0–255)', 150, 0, 255)
    min_area = get_int('Minimum object area in pixels', 300, 1)
    grey = cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY)
    grey = cv2.GaussianBlur(grey, (5, 5), 0)
    _, mask = cv2.threshold(grey, bright, 255, cv2.THRESH_BINARY)
    found = find_objects(mask, min_area)
    result = photo.copy()
    for i, contour in enumerate(found, 1):
        labelled_box(result, contour, str(i))
    print(f'{BOLD}Detected bright objects: {len(found)}{RESET}')
    if found:
        areas = [cv2.contourArea(c) for c in found]
        biggest = areas.index(max(areas))
        for i, area in enumerate(areas):
            print(f'  Object {i+1}: {area:.1f} square pixels' + ('  ← BIGGEST' if i == biggest else ''))
        labelled_box(result, found[biggest], f'{biggest+1} BIG')
    else:
        print('Tip: Try lowering brightness threshold or minimum area.')
    return [('Brightness mask', mask), ('Detected objects', result)]


def red_objects(photo):
    area = get_int('Minimum red object area', 300, 1)
    hsv = cv2.cvtColor(photo, cv2.COLOR_BGR2HSV)
    low = cv2.inRange(hsv, (0, 80, 50), (10, 255, 255))
    high = cv2.inRange(hsv, (170, 80, 50), (179, 255, 255))
    mask = cv2.bitwise_or(low, high)
    found = find_objects(mask, area)
    result = photo.copy()
    for i, contour in enumerate(found, 1):
        labelled_box(result, contour, str(i))
    print(f'{BOLD}Red objects detected: {len(found)}{RESET}')
    return [('Red mask', mask), ('Red objects', result)]


def poster(photo):
    name = input('Poster text [MY PHOTO]: ').strip() or 'MY PHOTO'
    border = (255, 180, 0)
    height, width = photo.shape[:2]
    result = cv2.copyMakeBorder(photo, 14, 60, 14, 14, cv2.BORDER_CONSTANT, value=border)
    cv2.rectangle(result, (17, height + 20), (width + 10, height + 66), (25, 25, 25), -1)
    # Scale long captions to fit the image width.
    font = cv2.FONT_HERSHEY_SIMPLEX
    scale = 0.8
    while scale > 0.3 and cv2.getTextSize(name, font, scale, 2)[0][0] > width - 35:
        scale -= 0.05
    cv2.putText(result, name, (27, height + 48), font, scale, (255, 255, 255), 2, cv2.LINE_AA)
    return [('Custom poster', result)]


def effects(photo):
    grey = cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(photo, (31, 31), 0)
    edges = cv2.Canny(photo, 100, 200)
    mirror = cv2.flip(photo, 1)
    return [('Greyscale', grey), ('Blurred', blur), ('Edges', edges), ('Mirrored', mirror)]


def changes(photo):
    height, width = photo.shape[:2]
    rectangle = photo.copy()
    rectangle[min(50, height-1):min(150, height), min(50, width-1):min(250, width)] = (0, 0, 255)
    crop = photo[min(100, height-1):min(300, height), min(200, width-1):min(400, width)]
    if crop.size == 0:
        crop = photo.copy()
    no_blue = photo.copy()
    no_blue[:, :, 0] = 0
    return [('Red rectangle', rectangle), ('Cropped image', crop), ('Blue channel removed', no_blue)]


def inspect(photo):
    height, width = photo.shape[:2]
    row, column = min(100, height - 1), min(200, width - 1)
    print(f'Image shape (height, width, channels): {photo.shape}')
    print(f'Pixel at row {row}, column {column} (blue, green, red): {photo[row, column].tolist()}')
    return [('Original photo', photo)]


def export(images, source):
    output = source.parent / (source.stem + '_PhotoLab_Results')
    output.mkdir(parents=True, exist_ok=True)
    for title, img in images:
        name = title.lower().replace(' ', '_') + '.png'
        destination = output / name
        if not cv2.imwrite(str(destination), img):
            print(f'Could not write {destination}')
    print(f'{GREEN}Results saved to:{RESET} {output}')


def main():
    print(f'\n{CYAN}{BOLD}╔══════════════════════════════════╗')
    print('║         OpenCV PHOTO LAB         ║')
    print(f'╚══════════════════════════════════╝{RESET}')
    print('Choose one JPG or PNG to get started.\n')
    photo, source = load_photo()
    if photo is None:
        return
    actions = {
        '1': ('Inspect image and pixel', inspect),
        '2': ('Red rectangle, crop, remove blue', changes),
        '3': ('Greyscale, blur, edges, mirror', effects),
        '4': ('Count bright objects and areas', bright_objects),
        '5': ('Count red objects', red_objects),
        '6': ('Make a custom poster', poster),
    }
    while True:
        print(f'\n{CYAN}{BOLD}PHOTO LAB MENU{RESET}  •  {source.name}')
        for number, (name, _) in actions.items():
            print(f' {number}. {name}')
        print(' 7. Run EVERY feature and export (includes poster)')
        print(' 8. Open another image')
        print(' 0. Exit')
        choice = input('\nChoose an option: ').strip()
        if choice == '0':
            print('Goodbye!')
            break
        if choice == '8':
            new_photo, new_source = load_photo()
            if new_photo is not None:
                photo, source = new_photo, new_source
            continue
        if choice in actions:
            title, function = actions[choice]
            results = function(photo)
            for name, img in results:
                show(name, img)
            answer = input('Export these results to PNG files? [y/N]: ').strip().lower()
            if answer in ('y', 'yes'):
                export(results, source)
        elif choice == '7':
            all_results = []
            for key in ('1', '2', '3', '4', '5', '6'):
                print(f'\n{actions[key][0]}')
                all_results.extend(actions[key][1](photo))
            export(all_results, source)
            print('All features completed. Results exported. Opening original photo.')
            show('Original photo', photo)
        else:
            print(f'{YELLOW}Please enter an option from 0 to 8.{RESET}')


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nExited safely.')

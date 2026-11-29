# OpenCV Photos 📸🔬

**Turn any JPEG or PNG into a hands-on image-processing experiment!** 🎨🧪✨

OpenCV Photos is an interactive **Python 3 + OpenCV** photo laboratory designed for **macOS Terminal**. Choose a picture using the macOS Finder file picker, experiment with pixels and filters, count objects, create a poster, and save PNG results — all from one menu. No Google Colab and no separate Photo A/Photo B required. 🚀

## ✨ Features

- 📂 **Finder file picker** — open any JPG, JPEG or PNG image
- 🔎 **Inspect images** — view dimensions, BGR channels and individual pixel values
- 🟥 **Change pixel values** — draw a red rectangle, crop a photo and remove the blue channel
- ⚫ **Grayscale** — convert colourful images to monochrome
- 🌫️ **Gaussian blur** — smooth image details
- ✏️ **Edge detection** — find outlines using Canny
- 🪞 **Mirror** — reflect a photograph horizontally
- 🔢 **Object counting** — detect and label bright regions
- 📐 **Area analysis** — measure areas in square pixels and identify the largest region
- 🔴 **Red detection** — detect red objects using HSV thresholding
- 🖼️ **Poster creator** — add a coloured border and custom caption
- 💾 **PNG export** — save processing results next to your source photo
- 🎛️ **Interactive menu** — repeat experiments or switch images without restarting

## 🖥️ Requirements

- macOS (recommended; Finder file picker and Preview integration)
- Python 3.9 or newer
- `opencv-python` (installed through `requirements.txt`)
- Terminal and an image in `.jpg`, `.jpeg` or `.png` format

On other systems, the program attempts a Tkinter file picker or prompts you to paste an image path.

## ⚙️ Installation — Mac Terminal

### 1. Clone the repository

```bash
git clone https://github.com/Python-Swift15/OpenCV-Photos.git
cd OpenCV-Photos
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install OpenCV

```bash
python3 -m pip install -r requirements.txt
```

### 4. Run the program

```bash
python3 OpenCV_Photo_Lab.py
```

✅ Choose a JPG/PNG when the Finder window appears.

### 🔄 Run again later

```bash
cd OpenCV-Photos
source .venv/bin/activate
python3 OpenCV_Photo_Lab.py
```

If you're not in the folder containing the project, navigate to its location first. To leave the environment, run `deactivate`.

## 🎛️ Terminal menu

```text
╔══════════════════════════════════╗
║         OpenCV PHOTO LAB         ║
╚══════════════════════════════════╝

1. Inspect image and pixel
2. Red rectangle, crop, remove blue
3. Greyscale, blur, edges, mirror
4. Count bright objects and areas
5. Count red objects
6. Make a custom poster
7. Run EVERY feature and export (includes poster)
8. Open another image
0. Exit
```

## 🧭 How to use

1. 🚀 Launch the Python program in Terminal.
2. 📂 Select **one** image from Finder.
3. 🎛️ Enter a menu number to choose an experiment.
4. 🖼️ For individual experiments, view the results in **Preview**.
5. 💾 Enter `y` if you want to export that experiment's images.
6. 🧪 Select **7** to run all experiments in sequence and save every result.
7. 🔄 Select **8** to open another photo, or **0** to exit.

For object counting, you can adjust the brightness threshold and minimum object size. For the poster, type your own caption.

## 🔬 How it works

| Tool | OpenCV technique |
| --- | --- |
| Image loading | `cv2.imread`, `cv2.resize` |
| Pixel inspection | NumPy image array indexing |
| Channel editing | Modify the blue/green/red (BGR) arrays |
| Greyscale | `cv2.cvtColor` |
| Blur | `cv2.GaussianBlur` |
| Edge detection | `cv2.Canny` |
| Mirror | `cv2.flip` |
| Bright objects | Greyscale threshold + `cv2.findContours` |
| Red objects | HSV conversion + two red colour ranges |
| Object size | `cv2.contourArea` |
| Labels | `cv2.rectangle`, `cv2.putText` |
| Export | `cv2.imwrite` |

### 📏 Important note about counting

The program detects **separate image regions**, not named real-world objects. Bright-object counting works best with light objects spaced apart against a dark background. Touching objects may merge into one region; changing the threshold or minimum area can improve results. Red-object detection works best when regions are strongly red.

## 💾 Output

Individual results can be saved on demand. Option **7** automatically writes every experiment's output into a folder named like:

```text
YourPhoto_PhotoLab_Results/
├── original_photo.png
├── red_rectangle.png
├── cropped_image.png
├── blue_channel_removed.png
├── greyscale.png
├── blurred.png
├── edges.png
├── mirrored.png
├── brightness_mask.png
├── detected_objects.png
├── red_mask.png
├── red_objects.png
└── custom_poster.png
```

The results folder is created **next to the image you selected**, not necessarily inside this GitHub repository.

## 📁 Repository structure

```text
OpenCV-Photos/
├── OpenCV_Photo_Lab.py  # Interactive main program
├── requirements.txt     # Python package dependencies
├── .gitignore           # Exclude environments and results
└── README.md            # Setup instructions and documentation
```

## 🛠️ Troubleshooting

**`ModuleNotFoundError: No module named 'cv2'`**

Activate the environment with `source .venv/bin/activate` and reinstall using `python3 -m pip install -r requirements.txt`.

**Finder doesn't open**

Check that macOS allows Terminal to show system dialogs. If the AppleScript picker is unavailable, the program lets you drag an image into Terminal to paste its path.

**Nothing was detected**

Try lowering the brightness threshold or minimum object area, and use a photo with better contrast and separated objects. Red detection is colour based rather than AI recognition.

**No results folder found**

Look in the folder containing the photo you opened. Running a single experiment only exports files when you answer `y` to the export prompt.

## 🌟 Future improvements

- 🎚️ Live sliders for brightness and area thresholds
- 🧩 More advanced filters and artistic effects
- 📊 Colour histograms and additional pixel statistics
- 🎨 Custom poster themes and text placement
- 🖥️ Optional graphical interface
- 🧠 More intelligent object segmentation

## 🔗 Related coding projects

These experiments helped develop the image-processing foundations for my DofE coding work.

| Project | Connection |
| --- | --- |
| [Image-ASCII](https://github.com/Python-Swift15/Image-ASCII) | Working image-to-ASCII prototype with RGB terminal colours and text styling. |
| [Encoding-Formats](https://github.com/Python-Swift15/Encoding-Formats) | Text encoding showroom for Unicode, ASCII, multilingual text and byte patterns. |

## 📜 License

Open source - Feel free to take inspiration!

---

**Made with Python 🐍 and OpenCV 📸 — explore, experiment, create!** ✨

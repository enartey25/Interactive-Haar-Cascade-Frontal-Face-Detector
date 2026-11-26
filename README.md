<!-- readme-art:start -->
<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-dark.svg">
  <img src="assets/readme/hero-light.svg" width="100%" alt="Haar Face Detector: Real-time webcam face detection with Viola-Jones Haar cascades, tunable live with sliders for size and stability.">
</picture>

<img src="https://img.shields.io/badge/status-shipped-ff3b30?style=for-the-badge&labelColor=0a0a0a" alt="status: shipped"> <img src="https://img.shields.io/badge/library-OpenCV%204.8%2B-ff3b30?style=for-the-badge&labelColor=0a0a0a" alt="library: OpenCV 4.8+">

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/stats-dark.svg">
  <img src="assets/readme/stats-light.svg" width="100%" alt="2001 Viola-Jones, still on CPU; 5 live tuning sliders; 0 GPU needed">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/flow-dark.svg">
  <img src="assets/readme/flow-light.svg" width="100%" alt="How it works: Capture → Grayscale → Detect → Tune">
</picture>

<p align="center"><img src="https://skillicons.dev/icons?i=python,opencv&theme=dark" alt="Built with: python, opencv"></p>
<!-- readme-art:end -->

---

## Introduction

Have you ever wondered **how apps like Zoom and Snapchat detect your face**?  

This project makes use of **Haar Cascade-based frontal face detection**, one of the classical computer vision techniques introduced by **Paul Viola** and **Michael Jones** in 2001. Their innovation allowed for fast CPU-based face detection in a time where GPUs weren't the norm.

Although Haar cascades in modern times have been replaced by **Convolutional Neural Networks**, they are still used in lightweight applications, such as microcontrollers with limited RAM. 

I created this project to explore real-time face detection with a GUI, so I can experiment with parameter tuning and experience the pros and cons of classical CV techniques firsthand.

By the end, you’ll learn:  

- How adjustments to **minSize**, **maxSize**, and **minNeighbors** affect detection stability.  
- Why Haar cascades can struggle with **glasses, tilt, and lighting variations.**  
- How **interactive parameter tuning** can make a classical detector usable.  

---

## Features

- Real-time **frontal face detection** using OpenCV's frontal face Haar cascases.  
- Interactive **trackbars** to adjust:  
  - **MinSize (width & height)** – minimum detectable face dimensions.  
  - **MaxSize (width & height)** – to filter oversized false positives.  
  - **MinNeighbors** – control detection stability and reduce jitter  
- Adjustable `scaleFactor` (modifiable in code)  
- Real-time bounding box visualization.  
- Logging detected face counts for debugging.  
- Adaptable to multiple webcam resolutions and user face sizes  

---

## Tools & Requirements

**Software:**  

- Python 3.10+  
- OpenCV 4.8+  
- Git  

**Hardware:**  

- Standard webcam  
- CPU capable of ~50 FPS live processing (Haar cascades are lightweight and CPU-friendly)  

---

## Installation

Clone the repository and install dependencies:

```bash
# Clone the repository
git clone https://github.com/enartey25/interactive-haar-frontal-face-detector.git
cd interactive-haar-frontal-face-detector

# Optional: create a virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# Install dependencies
pip install opencv-python
pip install opencv-contrib-python  # extra Haar cascades included
```

> Tip: `opencv-contrib-python` includes cascades like `haarcascade_eye_tree_eyeglasses.xml`, which are useful for experimentation.  

---

## Usage

Run the detector:

```bash
python face_detector.py
```

**Interactive Trackbars:**

| Trackbar        | Function                                                                 |
|-----------------|-------------------------------------------------------------------------|
| Minsize Width   | Minimum face width in pixels                                             |
| Minsize Height  | Minimum face height in pixels                                            |
| Maxsize Width   | Maximum face width in pixels                                             |
| Maxsize Height  | Maximum face height in pixels                                            |
| Neighbors       | Minimum neighboring rectangles for positive detection (stability)       |

- Adjust the trackbars **in real time** to calibrate detection parameters.  
- Press **`q`** to exit the live feed.  

---

## Calibration Process & Insights

Here’s how the detector was developed and optimized:  

1. **Starting Point:**  
   - `scaleFactor = 1.1`, `minNeighbors = 3`  
   - No `minSize` or `maxSize`  
   - Result: There were many false positives and jittery bounding boxes, indicating low confidence.  

2. **Early Observations:**  
   - Logged `len(face)` to monitor detection count and found that it oscillated between 0–2 faces.  
   - Haar cascades require frontal faces, so small head movements caused detection failures.  

3. **Scale Factor Adjustment:**  
   - Reduced `scaleFactor` to 1.01 and later to 1.0075. This improved stability but came with a slight FPS trade-off.  

4. **MinSize Calibration:**  
   - Initially used **15% of frame width/height**, but there were still many small false positives.  
   - Switched to **manual tuning** of 80×80, then 90×95, and finally 120×140 pixels.  

5. **MaxSize Constraints:**  
   - Added maxSize 200×200 pixels. This eliminated oversized false positives.  

6. **MinNeighbors Tuning:**  
   - Adjusted interactively to reduce jitter while keeping sensitivity.  

7. **User Adaptation:**  
   - Detection fails with glasses or occlusions.  
   - Webcam resolutions and user face dimensions vary, therefore interactive trackbars allow dynamic calibration.  
   - `scaleFactor` remains adjustable in code.  

---

## Results

- False positives significantly reduced.  
- Bounding boxes became more stable  
- Detector is adaptable to different users and webcams  
- Limitations:  
  - Glasses and occlusions  
  - Head tilt  
  - Extreme lighting  

---

## Recommendations 

- Add additional Haar cascades (e.g., profile faces, glasses)  
- Implement frame smoothing to reduce bounding box jitter. 
- Upgrade to **CNN-based face detection** for better tilt and occlusion handling.  
- Support multiple cameras or video files  

---

## References

- Gonzalez, R. C., & Woods, R. E. (2018). Digital Image Processing, 4th Edition.
- OpenCV Cascade Classifier: https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html 
- OpenCV Python Tutorials: (https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html)  

---

## License

MIT License – see [LICENSE](LICENSE)

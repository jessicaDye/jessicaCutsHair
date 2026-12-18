# Jessica Cuts Hair — Computer Vision Hairstyle Recommender

## Overview

Jessica Cuts Hair is a real-time computer vision application that analyzes facial geometry, classifies facial shapes, recommends hairstyles, and renders virtual hairstyle overlays using a live webcam feed.

The project combines approximately ten years of professional cosmetology and barbering experience with computer vision, computational geometry, and software engineering.

Rather than relying on a pretrained facial shape classifier, the application implements a custom, rule-based classification algorithm using geometric relationships between facial landmarks.

## Features

- Real-time facial landmark detection
- Euclidean distance calculations
- Facial proportion and ratio analysis
- Rule-based facial shape classification
- Ranked hairstyle recommendations
- Short and long hairstyle preference categories
- Dynamic hairstyle asset selection
- Real-time virtual hairstyle overlays
- Alpha blending and transparency handling
- Dynamic image scaling and positioning
- Frame boundary clipping
- Background audio integration

## Facial Shape Classification

The application currently supports six facial shape categories:

- Oval
- Oblong
- Round
- Square
- Heart
- Diamond

Classification is determined using three primary geometric ratios:

| Ratio | Calculation |
|---|---|
| Face ratio | Facial length / facial width |
| Forehead ratio | Forehead width / facial width |
| Jaw ratio | Jaw width / facial width |

Additional relationships between forehead width, jaw width, and cheekbone prominence are used to distinguish facial shape categories.

Classification thresholds are preliminary and subject to further testing and refinement.

## Recommendation System

The recommendation system provides three ranked hairstyle recommendations for each facial shape and hairstyle length combination, resulting in 36 recommendation entries.

Hairstyle recommendations incorporate professional knowledge of facial balance, proportion, volume, and haircut design.

Recommendations are organized by hairstyle length rather than gender.

## System Architecture

The application follows a modular software architecture.

| File | Responsibility |
|---|---|
| `main.py` | Initial Haar cascade facial detection prototype |
| `landmarks.py` | Real-time facial landmark processing and application integration |
| `proportions.py` | Euclidean distance calculations |
| `classifications.py` | Rule-based facial shape classification |
| `recommendations.py` | Ranked hairstyle recommendation system |
| `overlay.py` | Image scaling, positioning, clipping, and alpha blending |

## Processing Pipeline

1. Capture live webcam input.
2. Detect facial landmarks using MediaPipe.
3. Convert normalized landmark coordinates into pixel coordinates.
4. Calculate facial dimensions using Euclidean distance.
5. Calculate normalized facial proportions.
6. Classify facial shape.
7. Retrieve ranked hairstyle recommendations.
8. Select the corresponding hairstyle asset when available.
9. Scale and position the hairstyle relative to facial landmarks.
10. Render the virtual hairstyle using alpha blending.

## Technologies

- Python 3.11
- OpenCV
- MediaPipe
- NumPy
- Pygame
- Git and GitHub

## Installation

Create and activate a Conda environment:

```bash
conda create -n hairCV python=3.11
conda activate hairCV
```

Install the required dependencies:

```bash
python -m pip install opencv-python==4.11.0.86 mediapipe==0.10.21 numpy==1.26.4 pygame
```

Run the application from the repository root:

```bash
python landmarks.py
```

Press `Q` to exit the application.

The current prototype requires a compatible webcam, transparent hairstyle PNG assets, and a locally supplied background audio file.

## Current Development Status

This project is an actively developed proof of concept.

Two virtual hairstyle assets have been integrated:

- Side-swept bangs
- Curtain bangs

Automatic recommendation-based rendering has been demonstrated for the Oval classification. Additional classification and rendering pathways require further testing.

Recommendations without corresponding image assets are displayed as text.

## Future Development

- Expand the virtual hairstyle asset library.
- Implement interactive hairstyle cycling.
- Implement interactive hairstyle length selection.
- Refine facial classification thresholds.
- Improve landmark measurement stability.
- Introduce head rotation compensation.
- Improve hairstyle placement and realism.
- Evaluate classification accuracy across diverse facial geometries.
- Introduce additional user customization options.
- Implement optional audio controls.

## Audio and Asset Attribution

Background music: Electro-Light — Throwback [NCS Release].

Third-party music and hairstyle image assets remain subject to their respective copyright and licensing requirements.

## Author

Jessica Dye

Computer Information Systems — Niagara University

This project represents an interdisciplinary application of professional hairstyling experience, computer vision, computational geometry, and software development.

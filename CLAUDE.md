# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Manim (Mathematical Animation Engine) project for creating mathematical animations and visualizations. The repository contains Python scripts that generate educational math videos using the Manim library.

## Environment Setup

The project uses conda for environment management:

```bash
# Activate the manim environment
conda activate manim

# Deactivate when done
conda deactivate
```

Or use the provided activation script:

```bash
source activate.sh
```

## Running Animations

To render a Manim animation:

```bash
# Basic render (480p, 15fps)
manim [script_name].py [ClassName]

# High quality render (1080p, 60fps)
manim -pqh [script_name].py [ClassName]

# Preview render (low quality, fast)
manim -pql [script_name].py [ClassName]
```

Example:

```bash
manim CubeAnimation0403/cube_manim.py CubeAnimation
```

## Project Structure

- `install_manim.py` - Main installation script and scene definitions
- `videoToDO/` - Contains completed video files
- `media/` - Manim's output directory structure
  - `videos/` - Rendered video files
  - `images/` - Generated images
  - `Tex/` - LaTeX compilation cache
  - `texts/` - Text rendering cache

## Code Architecture

### Scene Classes

All animations inherit from Manim's `Scene` class with a `construct()` method that defines the animation sequence.

## Common Manim Operations

- `self.play()` - Execute animations
- `self.wait()` - Pause between animations
- `Create()` - Draw object creation
- `FadeIn()`/`FadeOut()` - Opacity transitions
- `Rotate()` - Rotation animations
- `VGroup()` - Group multiple objects

# Video Production Instructions

This animation demonstrates how the area between two circular arcs equals exactly 1/4 of the square's area through geometric rearrangement.

## Detailed Production Steps

### Step 1: Create Basic Square

1. Draw a 10×10 square centered on screen
2. Display text "正方形" above the square
3. Label bottom edge "10" and right edge "10"

### Step 2: Add Diagonal Lines

1. Draw solid diagonal from top-left to bottom-right

### Step 3: Draw Circular Arcs

1. Draw quarter circle arc: center at bottom-right corner, radius 10
2. Draw semicircle arc: center at midpoint of bottom edge, radius 5
3. Ensure accurate calculation of arc intersection points

### Step 4: Identify Three Target Regions

1. Region A: Top-left area bounded by square's top edge and top-left to bottom-right diagonal and quarter
2. Region B: Bottom-left area bounded by quarter circle and square's two diagonals
3. Region C: Bottom-right lens shape bounded by top-left to bottom-right diagonal and semicircle

### Step 5: Initial Color Display

1. Color all three regions (A, B, C) blue simultaneously
2. Display question: " 阴影面积 = ?"
3. Pause 1 seconds for viewer contemplation

### Step 6: Add Rotation Reference Point

1. Draw dotted diagonal from top-right to bottom-left
2. Two diagonals divide square into 4 triangular sections3. Two diagonals divide square into 4 triangular sections
3. Add small yellow dot at square's center
   as rotation center

### Step 7: First Transformation Preparation

1. Change Region C (bottom-right lens) color to white
2. Add arrow indicating upcoming rotation direction
3. Display text: "Rotate this region 90° clockwise around center"

### Step 8: Execute Rotation Animation

1. Smoothly rotate white Region C 90° clockwise around center
2. Rotation duration: 2 seconds
3. Ensure rotated region overlaps with corresponding bottom-left position

### Step 9: Show Overlap Effect

1. Restore rotated region color to blue
2. Make Region B and rotated Region C blink together
3. Blinking: opacity alternates between 0.3 and 0.8, repeat 3 times
4. Display text: "These two regions now combine into a leaf shape"

### Step 10: Second Transformation Preparation

1. Change combined leaf shape to white
2. Add reflection line indicator - diagonal from top-left to bottom-right

### Step 11: Execute Reflection Animation

1. Reflect white leaf shape along top-left to bottom-right diagonal
2. Reflection duration: 2 seconds
3. Ensure accurate alignment with right counterpart after reflection

### Step 12: Final Result Display

1. Restore all transformed regions to blue
2. All three blue regions now form a perfect triangle
3. Make entire triangle blink
4. Display result: "Area = 25 units^2 = 1/4 of square's area"

### Step 13: Conclusion Emphasis

1. Fade to final message "关注我 ❤️ 每天进步一点点"

## Technical Implementation Requirements

### Animation Parameter Settings

- Total animation length: approximately 60-70 seconds
- Frame rate: 60fps
- Resolution: 1080p
- Background color: white

### Color Scheme

- Square border: black, line width 2
- Diagonals: black solid/dashed, line width 1.5
- Arcs: black, line width 1.5
- Shaded regions: blue, opacity 0.6
- Transform regions: white, opacity 0.8
- Rotation center: yellow

### Text Display Requirements

- Font: Arial or similar sans-serif
- Size: title 24pt, description 18pt
- Position: text outside animation area, not blocking graphics

This step-by-step guide will help creators produce a clear and accurate mathematical demonstration animation.

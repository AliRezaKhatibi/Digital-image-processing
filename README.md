# Digital Image Processing

An educational repository focused on digital image processing and computational approaches to working with digital images.

## Explore

This repository is intended as a learning resource for students interested in image processing and computer vision. Start with the existing material in these directories:

- [Noise Removal](Noise%20Removal/)
- [RGB Channel Adjustment in Images](RGB%20Channel%20Adjustment%20in%20Images/)
- [Resizing](Resizing/)
- [Separation of color channels (RGB)](Separation%20of%20color%20channels%28RGB%29/)
- [Switch RGB channels](Switch%20RGB%20channels/)
- [Red-to-blue intensity conversion](red_to_blue_intensity_conversion/)

Inspect individual files for dependencies and input-image requirements.

## Suggested study path

1. Image representation and pixel values
2. Intensity transformations and histograms
3. Spatial filtering and noise reduction
4. Edge detection and image analysis

This study path is a suggested curriculum, not a claim that every topic is already implemented here.

## Getting started

```bash
git clone https://github.com/AliRezaKhatibi/Digital-image-processing.git
cd Digital-image-processing
```

Inspect the files and their imports to identify required dependencies.

## Original description

# Digital-image-processing
Digital image processing is a branch of digital signal processing that tries to use and apply image processing computer algorithms in digital images.

## Image array conventions

- Grayscale images typically have shape `(height, width)`; color arrays commonly have shape `(height, width, channels)`.
- OpenCV commonly reads color images in BGR order, while Matplotlib expects RGB. Convert explicitly before displaying.
- Convert unsigned 8-bit arrays to a floating-point type before arithmetic that may overflow or produce negative values. State whether intensities use `[0, 255]` or `[0, 1]`.
- When comparing filters, keep the same input image and report kernel size, boundary handling, and output scaling.

## Runnable example

With NumPy installed, run [`examples/image_arithmetic.py`](examples/image_arithmetic.py) from the repository root:

```bash
python examples/image_arithmetic.py
```

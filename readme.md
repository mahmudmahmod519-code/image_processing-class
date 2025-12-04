## Class Overview

1. Image_process is a custom image-processing class built using:

    1. OpenCV

    2. NumPy

    3. SciPy

    4. Matplotlib

## It supports:

- Color and grayscale images

- Histogram analysis

- Brightness and contrast manipulation

- Blurring and smoothing

- Multiple edge-detection operators (Roberts, Sobel, Prewitt, Laplacian, Canny)

- Sharpening filters

- Custom kernels

### Mode Enum
```python
class Mode(Enum):
    NEGATIVE_MODE=-1
    SHRINK_MODE=0
    BULR_MODE=1
    STRITCH_MODE=2
    DAREKER_MODE=3
    WHITER_MODE=4
    GRAY_MODE=5
```

| Mode              | Description                           |
| ----------------- | ------------------------------------- |
| **NEGATIVE_MODE** | Inverts pixel values (image negative) |
| **SHRINK_MODE**   | Reduces brightness (scale down)       |
| **BULR_MODE**     | Applies blur (box blur)               |
| **STRITCH_MODE**  | Increases contrast                    |
| **DAREKER_MODE**  | Darkens the image                     |
| **WHITER_MODE**   | Brightens the image                   |
| **GRAY_MODE**     | Converts image to grayscale           |


### Constructor
```python
def __init__(self,src,for_dev=False):
```
#### Parameters:

- *src* — Path to the image file.

- *for_dev*=True

- Loads image in grayscale.

- Enables edge detection and kernel-based operations.

- *for_dev*=False

- Loads image in color (BGR).

- If for_dev=True, the object assumes you want to work with grayscale image-processing tools.

### Display Current Image

```python
    #Displays the currently modified image.
def show_image(self):
    cv2_imshow(self.__src)
```


### Core Filters (image_filter_mode)
```python
def image_filter_mode(self,mode):
```
#### Supported filters:
1. Negative
```python
self.__src = 255 - self.__src
```
2. Brightness / Contrast

Using:

```python
cv2.convertScaleAbs(self.__src, alpha=?, beta=?)
```
- alpha < 1 → shrink brightness

- alpha > 1 → stretch brightness

- beta > 0 → brighten

- beta < 0 → darken

3. Blur

```python
cv2.blur(self.__src, (10,20))
```

4. Grayscale
```python
cv2.cvtColor(self.__src, cv2.COLOR_RGB2GRAY)
```

### Histogram Plot

```python
def draw_histogram(self):
```

- Displays histogram of pixel intensities:

Grayscale image → one line

Color image → three lines (R, G, B)

- Uses:
```python
cv2.calcHist()
```
### Edge Detection Methods

These methods only work in grayscale mode.

1. Roberts Operator
```python
def ropert(self,x=False,y=False):
```

Uses basic Roberts kernels:
```python
Gx = [[0,1],
      [-1,0]]

Gy = [[1,0],
      [0,-1]]
```
#### Options:

x=True → return Gx

y=True → return Gy

#### Default → magnitude: √(Gx² + Gy²)

2. Sobel Operator
```python
Gx = cv2.Sobel(self.__src, cv2.CV_64F, dx=1, dy=0)
Gy = cv2.Sobel(self.__src, cv2.CV_64F, dx=0, dy=1)
```

Produces edges in:

Horizontal direction

Vertical direction

Combined magnitude

3. Prewitt Operator

Uses custom kernels:
```python
Gx = [[1,0,-1],
      [1,0,-1],
      [1,0,-1]]

Gy = [[-1,-1,-1],
      [0, 0, 0],
      [1, 1, 1]]
```
4. Laplacian Operator
```python
matrix = cv2.Laplacian(self.__src, cv2.CV_64F)
```

Detects edges in all directions simultaneously.

5. Canny Edge Detector
```python
cv2.Canny(self.__src,100,200)
```

A more advanced multi-stage detection algorithm.

### Smoothing and Sharpening
1. Kirsch Operator
```python
def kirsch(self,diraction='all'):
```

Uses 4 main directional kernels:

- north

- south

- left

- right

You can combine directions:

'nl', 'nr', 'sl', 'sr'

'all' → combine all directions

2. High-Pass Filter (Sharpening)

```python
kernel = [[-1,-1,-1],
          [-1, 8,-1],
          [-1,-1,-1]]
```

Sharpen edges by enhancing intensity changes.

3. Median Blur
```python
cv2.medianBlur(self.__src,5)
```

Removes noise while keeping edges.

## Example Usage
imagePath="/content/download.jfif"

image_gray = Image_process(imagePath, True)
image_color = Image_process(imagePath, False)

### Apply Negative filter
image_gray.image_filter_mode(Image_process.Mode.NEGATIVE_MODE.value)
image_gray.show_image()

### Apply Sobel edge detection
image_gray.sobel()
"""
Build an Image Editor in NumPy

Assembled from your step-by-step solutions.
"""

import numpy as np

# Step 1 - to_float
import numpy as np

def to_float(image):
    """
    Convert a uint8 image into a float64 image with pixel values
    normalized to the range [0.0, 1.0].

    Parameters:
        image (np.ndarray): Input image with uint8 data type.

    Returns:
        np.ndarray: A new float64 array with the same shape as the
                    input image and values divided by 255.
    """
    return image.astype(np.float64) / 255.0

# Step 2 - to_uint8
def to_uint8(image):
    """
    Convert a floating-point image into uint8 pixel values.

    Pixel values are first clipped to the range [0.0, 1.0],
    then multiplied by 255 and rounded to the nearest integer.

    Parameters:
        image (np.ndarray): Input floating-point image of any shape.

    Returns:
        np.ndarray: A new uint8 array with the same shape as the input.
    """
    image = np.clip(image, 0.0, 1.0)
    return np.round(image * 255).astype(np.uint8)

# Step 3 - crop (not yet solved)
# TODO: implement

# Step 4 - flip (not yet solved)
# TODO: implement

# Step 5 - rotate_quarter (not yet solved)
# TODO: implement

# Step 6 - adjust_light (not yet solved)
# TODO: implement

# Step 7 - to_grayscale (not yet solved)
# TODO: implement

# Step 8 - color_mask (not yet solved)
# TODO: implement

# Step 9 - blend (not yet solved)
# TODO: implement

# Step 10 - pad_edges (not yet solved)
# TODO: implement

# Step 11 - box_blur (not yet solved)
# TODO: implement

# Step 12 - edit_image (not yet solved)
# TODO: implement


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

# Step 3 - crop
def crop(image, top, left, height, width):
    """
    Extract a rectangular region from an image and return it as a copy.

    Parameters:
        image (np.ndarray): Input image of shape (H, W) or (H, W, 3).
        top (int): Starting row of the rectangle.
        left (int): Starting column of the rectangle.
        height (int): Number of rows to extract.
        width (int): Number of columns to extract.

    Returns:
        np.ndarray: A copy of the cropped image region.

    Raises:
        ValueError: If the crop dimensions are less than 1 or the
                    requested rectangle extends outside the image.
    """
    image_height, image_width = image.shape[:2]

    # Validate crop dimensions.
    if height < 1 or width < 1:
        raise ValueError("Crop height and width must be at least 1.")

    # Ensure the requested rectangle lies entirely within the image.
    if (
        top < 0
        or left < 0
        or top + height > image_height
        or left + width > image_width
    ):
        raise ValueError("Crop rectangle lies outside the image.")

    # Extract the rectangle and return an independent copy.
    return image[top:top + height, left:left + width].copy()

# Step 4 - flip
def flip(image, direction):
    """
    Mirror an image horizontally or vertically.

    Parameters:
        image (np.ndarray): Input image of shape (H, W) or (H, W, 3).
        direction (str): "horizontal" to swap left and right,
                         or "vertical" to swap top and bottom.

    Returns:
        np.ndarray: A new flipped array that does not share memory
                    with the original image.

    Raises:
        ValueError: If direction is neither "horizontal" nor "vertical".
    """
    # Select the axis along which the image should be flipped.
    if direction == "horizontal":
        axis = 1
    elif direction == "vertical":
        axis = 0
    else:
        raise ValueError(
            "Direction must be either 'horizontal' or 'vertical'."
        )

    # Flip the image and return an independent copy.
    return np.flip(image, axis=axis).copy()

# Step 5 - rotate_quarter
def rotate_quarter(image, turns=1):
    """
    Rotate an image clockwise by turns * 90 degrees.

    Parameters:
        image (np.ndarray): Input image of shape (H, W) or (H, W, 3).
        turns (int): Number of clockwise 90-degree rotations.
                     Negative values rotate counterclockwise.

    Returns:
        np.ndarray: A new rotated array that does not share memory
                    with the original image.
    """
    # Normalize turns so that negative values and full rotations work.
    turns = turns % 4

    # Return an independent copy if no rotation is needed.
    if turns == 0:
        return image.copy()

    rotated = image

    for _ in range(turns):
        # Swap the height and width axes, then flip horizontally.
        # This produces a 90-degree clockwise rotation.
        rotated = flip(np.swapaxes(rotated, 0, 1), "horizontal")

    return rotated

# Step 6 - adjust_light
def adjust_light(image, brightness=0.0, contrast=1.0):
    """
    Adjust the brightness and contrast of an image.

    Contrast is applied relative to middle gray (0.5), followed
    by the brightness adjustment. Pixel values are then clipped
    to the range [0.0, 1.0].

    Parameters:
        image (np.ndarray): Input floating-point image with values
                            in the range [0.0, 1.0].
        brightness (float): Amount added to every pixel.
        contrast (float): Factor controlling the distance of each
                          pixel from middle gray (0.5).

    Returns:
        np.ndarray: A new adjusted image with values limited
                    to the range [0.0, 1.0].
    """
    # Adjust contrast relative to middle gray.
    adjusted = (image - 0.5) * contrast + 0.5

    # Apply brightness adjustment.
    adjusted = adjusted + brightness

    # Clip pixel values to the valid range and return a new array.
    return np.clip(adjusted, 0.0, 1.0)

# Step 7 - to_grayscale
def to_grayscale(image):
    """
    Convert an RGB image into a grayscale image using weighted
    contributions from the red, green, and blue channels.

    Parameters:
        image (np.ndarray): Input floating-point RGB image of shape
                            (H, W, 3).

    Returns:
        np.ndarray: Grayscale image of shape (H, W), containing
                    floating-point pixel values.
    """
    # Extract the red, green, and blue channels.
    red = image[:, :, 0]
    green = image[:, :, 1]
    blue = image[:, :, 2]

    # Calculate grayscale values using the specified weights.
    grayscale = (
        0.299 * red
        + 0.587 * green
        + 0.114 * blue
    )

    return grayscale

# Step 8 - color_mask
def color_mask(image, color, tolerance):
    """
    Find pixels whose Euclidean color distance from a given color
    is less than or equal to the specified tolerance.

    Parameters:
        image (np.ndarray): Input floating-point RGB image of shape
                            (H, W, 3).
        color (tuple or np.ndarray): Target RGB color with three
                                    values between 0 and 1.
        tolerance (float): Maximum allowed Euclidean color distance.

    Returns:
        np.ndarray: Boolean array of shape (H, W), containing True
                    for pixels within the specified tolerance.
    """
    # Calculate the difference between each pixel and the target color.
    color_difference = image - np.asarray(color)

    # Calculate the Euclidean distance across the RGB channels.
    distances = np.linalg.norm(color_difference, axis=2)

    # Select pixels whose color distance is within the tolerance.
    return distances <= tolerance

# Step 9 - blend
def blend(top, bottom, weight):
    """
    Blend two images using a scalar weight or a per-pixel weight array.

    The output is calculated as:
        weight * top + (1 - weight) * bottom

    Parameters:
        top (np.ndarray): First floating-point image.
        bottom (np.ndarray): Second floating-point image with the
                             same shape as top.
        weight (float or np.ndarray): Blending weight. A scalar
                                      applies to the entire image,
                                      while an (H, W) array provides
                                      an individual weight per pixel.
                                      Boolean masks are also supported.

    Returns:
        np.ndarray: A new blended image with the same shape as top.
    """
    weight = np.asarray(weight)

    # Convert boolean masks to numeric weights (True = 1, False = 0).
    if weight.dtype == np.bool_:
        weight = weight.astype(np.float64)

    # Add a channel dimension for per-pixel weights on RGB images.
    if weight.ndim == 2 and top.ndim == 3:
        weight = weight[..., np.newaxis]

    # Blend the two images using NumPy broadcasting.
    return weight * top + (1 - weight) * bottom

# Step 10 - pad_edges
def pad_edges(image, radius):
    """
    Add a border around an image by repeating its outermost pixels.

    Each new pixel is assigned the value of the nearest pixel
    from the original image. This also preserves the corner pixels.

    Parameters:
        image (np.ndarray): Input image of shape (H, W) or (H, W, 3).
        radius (int): Number of border rows and columns to add.
                      Must be a non-negative integer.

    Returns:
        np.ndarray: A new padded image with shape
                    (H + 2 * radius, W + 2 * radius)
                    or (H + 2 * radius, W + 2 * radius, 3).
    """
    # Get the original image dimensions.
    height, width = image.shape[:2]

    # Generate row and column positions, including the border.
    row_indices = np.arange(-radius, height + radius)
    col_indices = np.arange(-radius, width + radius)

    # Clamp indices to the valid image boundaries.
    row_indices = np.clip(row_indices, 0, height - 1)
    col_indices = np.clip(col_indices, 0, width - 1)

    # Use advanced indexing to construct and return the padded image.
    return image[row_indices[:, np.newaxis], col_indices[np.newaxis, :]]

# Step 11 - box_blur
def box_blur(image, radius):
    """
    Apply a box blur to an image by replacing each pixel with the
    mean of its surrounding square window.

    Edge pixels are handled using pad_edges(), which repeats the
    outermost image pixels.

    Parameters:
        image (np.ndarray): Input floating-point image of shape
                            (H, W) or (H, W, 3).
        radius (int): Radius of the blur window. Must be a
                      non-negative integer.

    Returns:
        np.ndarray: A new float64 blurred image with the same
                    shape as the input image.

    Raises:
        ValueError: If radius is negative or is not an integer.
    """
    # Validate the blur radius.
    if not isinstance(radius, (int, np.integer)) or radius < 0:
        raise ValueError("Radius must be a non-negative integer.")

    # Radius zero means no blur; return an independent copy.
    if radius == 0:
        return image.astype(np.float64, copy=True)

    height, width = image.shape[:2]

    # Add repeated edge pixels around the image.
    padded = pad_edges(image, radius)

    # Initialize the output as a float64 array.
    blurred = np.zeros(image.shape, dtype=np.float64)

    # Calculate the dimensions and area of the square window.
    window_size = 2 * radius + 1
    window_area = window_size * window_size

    # Accumulate corresponding pixels from every window position.
    # This loops over window offsets, not individual image pixels.
    for row_offset in range(window_size):
        for col_offset in range(window_size):
            blurred += padded[
                row_offset:row_offset + height,
                col_offset:col_offset + width
            ]

    # Divide by the window area to calculate the average.
    return blurred / window_area

# Step 12 - edit_image
def edit_image(image, operations):
    """
    Apply a sequence of editing operations to a uint8 RGB image.

    The image is converted to float64 before editing and converted
    back to uint8 after all operations have been completed.

    Supported operations:
        - crop: Extract a rectangular region.
        - flip: Mirror the image horizontally or vertically.
        - rotate: Rotate the image by quarter turns.
        - light: Adjust brightness and contrast.
        - blur: Apply a box blur.
        - gray: Convert the image to grayscale while preserving
                the three-channel RGB shape.
        - recolor: Replace pixels matching a specified color.

    Parameters:
        image (np.ndarray): Input uint8 RGB image of shape (H, W, 3).
        operations (list): List of (name, options) pairs, where
                           options is a dictionary of operation
                           parameters.

    Returns:
        np.ndarray: Edited uint8 RGB image.

    Raises:
        ValueError: If an unsupported operation name is provided.
    """
    # Convert the stored uint8 image into float64 values in [0, 1].
    result = to_float(image)

    # Apply each operation sequentially.
    for name, options in operations:

        if name == "crop":
            result = crop(
                result,
                options["top"],
                options["left"],
                options["height"],
                options["width"]
            )

        elif name == "flip":
            result = flip(
                result,
                options["direction"]
            )

        elif name == "rotate":
            result = rotate_quarter(
                result,
                turns=options.get("turns", 1)
            )

        elif name == "light":
            result = adjust_light(
                result,
                brightness=options.get("brightness", 0.0),
                contrast=options.get("contrast", 1.0)
            )

        elif name == "blur":
            result = box_blur(
                result,
                options["radius"]
            )

        elif name == "gray":
            # Calculate grayscale values using the weighted RGB sum.
            gray = to_grayscale(result)

            # Repeat grayscale values across all three color channels.
            result = np.repeat(
                gray[:, :, np.newaxis],
                3,
                axis=2
            )

        elif name == "recolor":
            # Find pixels whose colors match the target color.
            mask = color_mask(
                result,
                options["color"],
                options["tolerance"]
            )

            # Replace matching pixels with the new RGB color.
            result[mask] = options["new_color"]

        else:
            raise ValueError(f"Unsupported operation: {name}")

    # Convert the final edited image back to uint8.
    return to_uint8(result)


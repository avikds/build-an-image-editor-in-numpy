# Build an Image Editor in NumPy

Build a small photo editor with nothing but NumPy arrays. A color picture is an array of shape (height, width, 3), so every edit is an array operation you already know or are about to learn: casting between integer and float pixels, cropping with slices, mirroring and rotating with reversed axes, changing brightness and contrast, turning a picture gray with a weighted sum, selecting a color with a boolean mask, blending two pictures with broadcasting, and blurring with a sliding average. Each step shows the picture before and after your function runs. The last step joins all functions into one editor that applies a list of edits in order, and the final script uses it to paint a red house blue. No image files and no image library are needed.

## How to run

```bash
python scaffold.py
```

## Steps

- [x] **1.** to_float
- [x] **2.** to_uint8
- [x] **3.** crop
- [x] **4.** flip
- [x] **5.** rotate_quarter
- [x] **6.** adjust_light
- [x] **7.** to_grayscale
- [x] **8.** color_mask
- [x] **9.** blend
- [x] **10.** pad_edges
- [x] **11.** box_blur
- [x] **12.** edit_image

## Results

```
[1] the picture: shape (48, 64, 3), type uint8, values 30 to 255
    ================================================================
    ================================================================
    ====================================================.===========
    ================================================.........=======
    ===============================================...........======
    ----------------------------------------------.............-----
    -----------------------------------------------...........------
    ------------------------------------------------.........-------
    ----------------------------######------------------.-----------
    --------------------------##########----------------------------
    ------------------------##############--------------------------
    ----------------------##################------------------------
    ----------------------******************------------------------
    ------=============---******************------------------------
    --====================**    ******    **------------------------
    ======================**    ******    **------------------------
    ======================*******####*******::::::::::::::::::::::::
    ======================*******####*******::::::::::::::::::::::::
    ++++++++++++++++++++++*******####*******++++++++++++++++++++++++
    ++++++++++++++++++++++*******####*******++++++++++++++++++++++++
    ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

[2] the wall: 220 of 3072 pixels are close to the red of the house

[3] three edits
    blue house: shape (48, 64, 3), mean red 0.421, green 0.583, blue 0.658
    close-up, mirrored, more contrast: shape (32, 40, 3), mean red 0.565, green 0.577, blue 0.527
    soft gray, on its side: shape (64, 48, 3), mean red 0.546, green 0.546, blue 0.546

[4] recoloring changed 220 pixels, all of them on the wall: True
    the original picture is untouched: True

[5] the close-up
           ---------------------------------
          ::::::::::::::::::::::::::::::::::
    : ::::::::::::::::::######::::::::::::::
    ::::::::::::::::::##########::::::::::::
    ::::::::::::::::##############::::::::::
    ::::::::::::::##################::::::::
    ::::::::::::::++++++++++++++++++::::::::
    ::::::::::::::++++++++++++++++++:::=====
    ::::::::::::::++    ++++++    ++========
    ..............++    ++++++    ++========
    ..............+++++++%%%%+++++++========
    ..............+++++++%%%%+++++++========
    +++++++++++++++++++++%%%%+++++++++++++++
    +++++++++++++++++++++%%%%+++++++++++++++
    ++++++++++++++++++++++++++++++++++++++++
    ++++++++++++++++++++++++++++++++++++++++
```

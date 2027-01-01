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
- [ ] **9.** blend
- [ ] **10.** pad_edges
- [ ] **11.** box_blur
- [ ] **12.** edit_image

---

Built on Deep-ML.

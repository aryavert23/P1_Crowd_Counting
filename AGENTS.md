# Agent instructions

## Project context

This repository contains Project 1 for course 11761, Image and Video Analysis.
The project estimates beach occupancy by detecting people in images and
comparing the detections with point annotations exported from makesense.ai.

## Repository map

- `p1_crowd_counting.py`: command-line pipeline for loading images and
  annotations, running detection, calculating metrics, and saving debug images
  and a results CSV.
- `generate_submask.py`: currently an empty placeholder; inspect it before
  relying on it or extending its behavior.
- `Data/Raw_Images/`: sample beach images.
- `Data/Annotated_labels.csv`: sample annotations.
- `README.md`: project overview, workflow, evaluation rubric, and deliverables.

## Development guidance

- Keep changes focused on the requested task and follow the existing Python
  style. The main script uses OpenCV (`cv2`) and NumPy (`numpy`).
- The algorithm extension points in `p1_crowd_counting.py` are
  `build_background()`, `preprocess()`, and `detect_people()`. Preserve their
  existing interfaces and the command-line options unless the task requires a
  deliberate change.
- `detect_people()` must return one `(x, y)` point per detected person, in image
  pixel coordinates. Preserve the existing one-to-one point matching and
  image-level/person-level evaluation pipeline when changing detection logic.
- If using a background model, apply compatible preprocessing to both the
  background and each image. Respect the ROI mask, where white (`255`) marks
  valid beach pixels.
- Do not alter, remove, or regenerate source images or annotation data unless
  explicitly requested. Keep generated results and debug images out of source
  data.
- Update `README.md` when a change affects how the project is run, evaluated,
  or presented. Do not claim that a method or result exists unless it is
  implemented and supported by the repository.

## Validation

- For Python changes, run a syntax check on the modified modules, for example:
  `python -m py_compile p1_crowd_counting.py`.
- When dependencies are installed and relevant input data is available, also
  run the script with the documented CLI and inspect its metrics and output
  images. Report unavailable dependencies or data rather than implying this
  validation was performed.

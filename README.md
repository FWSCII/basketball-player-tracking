# Basketball Player Tracking

A computer vision project built with OpenCV. It detects basketball players in
game footage, estimates which team each player is on from their jersey colour,
and plots their positions on a top-down half-court diagram.

## How it works

1. **Player detection:** a MobileNet-SSD model, run through OpenCV's DNN module,
   finds the people in each frame.
2. **Court mapping:** a perspective transform maps the bottom centre of each
   bounding box (roughly the player's feet) onto the half-court diagram.
3. **Team classification:** you click a home jersey and then an away jersey in
   the first frame. Each click sets an HSV colour range, which is compared with
   the area around each detected player.
4. **Output:** the video and the court diagram are shown side by side and saved
   as an `.avi` file. In `main.py`, positions build up on the diagram over time.

## Project structure

```
├── src/
│   ├── main.py               # Latest version: detection, teams and court map
│   ├── previous_versions/    # Earlier stages of the project
│   │   ├── player_detection.py       # Detection only
│   │   ├── court_mapping.py          # Adds the top-down court map
│   │   ├── team_classification.py    # Adds teams based on jersey colour
│   │   └── yolo_kalman_tracking.py   # YOLOv3 and Kalman filter approach
│   ├── tools/                # Pick points and colours, extract video frames
│   └── experiments/          # CamShift, Haar cascades, homography, colour masks
├── data/                     # Input files and output; run scripts from here
└── requirements.txt
```

## Setup

Use Python 3.9 or 3.10. From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Videos, other sample images and model weights are not included in this
repository. To run `main.py`, add these files to `data/`:

| File | Description |
| --- | --- |
| `MobileNetSSD_deploy.caffemodel` | MobileNet-SSD Caffe weights that match the included `.prototxt.txt` file |
| `2.mp4` | Game footage from a fixed camera |

The scripts in `previous_versions/` that use MobileNet-SSD read `2.mkv` instead
of `2.mp4`. Some scripts in `tools/` and `experiments/` need other input files,
which are named in each script.

## Usage

The scripts use relative file paths, so run them **from the `data/` folder**:

```bash
cd data
python ../src/main.py
```

`main.py` is designed to work as follows (see [Known issues](#known-issues)
before running it):

1. When the first frame opens, click a home jersey and then an away jersey
   within 10 seconds.
2. Type `Offense` or `Defense` in the terminal. The current version asks for
   this but doesn't use it.
3. The result is saved to `data/output2.avi`, replacing any existing file with
   that name.

### Using your own video

The court mapping is set up for one camera angle. For a different video:

1. Find four court landmarks in the first frame, resized to 1080 pixels wide,
   and the same four points on the half-court diagram, resized to 539×607. The
   `pick_*` scripts in `src/tools/` show how to get coordinates by clicking, but
   some use different image sizes, so scale the coordinates to match.
2. Update `pts1` (video) and `pts2` (diagram) in `getM()`.
3. Check that the output `size` matches the combined width and height of the
   video and diagram. The current size, 1619×607, is for 16:9 video.

## Known issues

The code was moved from Jupyter notebooks without changing its logic, so
existing issues remain:

- **`main.py` stops with a `ZeroDivisionError`** when it checks the first
  detected player. `SmallBoxPos()` uses `0.05` for both the top and bottom of the
  jersey area, so its height is zero. `previous_versions/team_classification.py`
  uses `0.5` for the bottom and doesn't have this problem.
- **Team classification** always reads colours from the first frame, not the
  current one. The comparison also appears to be reversed: it measures the share
  of pixels that *don't* match each team, then picks the team with the higher
  share.
- **`yolo_kalman_tracking.py` needs code that isn't in this repository:** the
  `yolo3`, `yolo_matt` and `objecttracker` modules. It also needs `tqdm`, older
  versions of Keras and SciPy, and YOLOv3 weights.
- **Some scripts in `experiments/` are unfinished** and don't run to completion.
  `haar_cascade_detection.py` also uses a fixed Windows path for its classifier.

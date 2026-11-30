# Basketball Player Tracking

**This project turns ordinary basketball video into a top-down map of where
players have been on the court.** It's a computer vision prototype built with
Python and OpenCV. It finds people in each frame, uses jersey colour to label
them as home or guest, and marks their estimated positions on a half-court
diagram.

![Game video with home and guest labels on the left, and a half-court diagram filling with blue and green position dots on the right](results/demo.gif)

*Demo shown at 2× speed. [Watch the full result at normal speed](results/result.mp4)
(17 seconds).*

### What the demo shows

- **Left:** the game video. Each detected person is labelled `home` or `guest`,
  with a dot near their feet.
- **Right:** the court from above. Each dot is a position estimated from one
  frame, and the dots build up over time. They show where people were detected,
  but don't follow individual players.
- **Dot colours:** blue means home (white jerseys in this clip) and green means
  guest (black jerseys).

## Results

The demo was made with the current `main.py`, using all 517 frames of the clip:

| Measure | Result |
| --- | --- |
| People detected | 1,037 detections, or about 2 per frame |
| Frames with no detections | 102 of 517 |
| Home labels that matched the colour check | 76% of 194 detections |
| Guest labels that matched the colour check | 71% of 347 detections |

**These label results are a best case, not a general accuracy score:**

- The colour check is automatic and based on how light or dark each jersey looks,
  not on labels added by hand. It gave a clear answer for 541 of the 1,037
  detections.
- Results depend heavily on which jersey pixels are clicked. The demo uses
  simulated clicks at (598, 364) for home and (721, 317) for guest, in the first
  frame resized to 1080 pixels wide. They were chosen from the top results among
  420 hue combinations tested on this same clip. Half of the combinations scored
  50% or lower (the average of the home and guest scores), about the same as
  guessing.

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
├── results/                  # Demo GIF and full result video
├── third_party_licenses/     # Licenses for code and files from other projects
└── requirements.txt
```

## Setup

Use Python 3.9 or 3.10. From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Input videos, other sample images and model weights are not included in this
repository. To run `main.py`, add these files to `data/`:

| File | Description |
| --- | --- |
| `MobileNetSSD_deploy.caffemodel` | MobileNet-SSD Caffe weights that match the included `.prototxt.txt` file |
| `2.mp4` | Your game footage; a fixed camera works best |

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

- **Many players are missed**, and referees or spectators are sometimes detected
  and given a team label.
- **Map positions are approximate.** The court mapping uses one fixed set of
  points, so positions shift when the camera moves, as it does in the demo.
- **Team labels are unreliable for white and black jerseys**, including those in
  `2.mp4`. Team classification relies on hue, which doesn't clearly separate
  white from black. It works better when the jerseys have clearly different
  hues.
- **`yolo_kalman_tracking.py` needs code that isn't in this repository:** the
  `yolo3`, `yolo_matt` and `objecttracker` modules. It also needs `tqdm`, older
  versions of Keras and SciPy, and YOLOv3 weights.
- **`haar_cascade_detection.py` runs `sudo aplay 4611.wav` as an alarm** after
  repeated detections. This may ask for your password. `aplay` is a Linux
  command, and the sound file isn't included.

## Credits

- `yolo_kalman_tracking.py` is an unfinished experiment that `main.py` doesn't
  use. It's closely based on
  [keras-yolov3-KF-objectTracking](https://github.com/mattzheng/keras-yolov3-KF-objectTracking)
  by mattzheng (MIT License, Copyright (c) 2018 qqwweee). The text files in
  `data/model_data/` are copied from the same project. See the
  [full license](third_party_licenses/keras-yolov3-KF-objectTracking-LICENSE.txt).
- `image_processing_basics.py` uses sample code from the sources linked in that
  file.

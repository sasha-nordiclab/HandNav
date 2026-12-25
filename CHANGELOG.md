# Changelog

## 0.14.0 (2026-12-25)

- The hand tracker and its installer are no longer part of the addon: they are a separate download, [HandNav-Tracker](https://github.com/sasha-nordiclab/HandNav-Tracker). A tracker that is already installed keeps working.
- New setting "Tracker folder" for a tracker that is installed in another place.

## 0.13.1 (2026-12-25)

- Documentation only: the workbench was checked in the stable FreeCAD 26.3 with simulated gestures. The tracker does not need to be installed again.

## 0.13.0 (2026-11-28)

- Much less processor use: full frame rate only during gestures, the camera is off while FreeCAD is in the background, the preview only while the panel is visible. Run the tracker's installer again after the update.

## 0.12.0 (2026-11-25)

- Lock: hold the thumb up, or press Lock in the panel, and gestures are ignored until unlocked. Run the tracker's installer again after the update.

## 0.11.1 (2026-11-25)

- Over the face, only a hand at the same distance as the face is ignored, judged independently of the pose. Run the tracker's installer again after the update.

## 0.11.0 (2026-11-25)

- A hand that touches the face is ignored. Run the tracker's installer again after the update.

## 0.10.0 (2026-11-25)

- Acceleration: fast movements go further, slow ones are finer. Run the tracker's installer again after the update; the panel shows the command.

## 0.9.1 (2026-11-25)

- The tracker's installer prepares the libraries, so the first start no longer takes up to a minute.

## 0.9.0 (2026-11-25)

- HandNav is a workbench of its own, in the namespaced `freecad/HandNav` layout. The button in every workbench is optional.
- The hand tracker is a separate program with its own installer and uninstaller; the addon installs and downloads nothing.
- Every packet between addon and tracker carries a secret, the stop signal included.
- Sensitivity sliders in the panel that act at once.
- Zoom by pushing or pulling the pinch, as with the fist.

## 0.7.0 (2026-11-25)

- Preference pages and a gesture guide in FreeCAD.
- Smallest hand size, sturdier tracking near the face.
- One-hand control, standard views by raised fingers, double squeeze to fit all.

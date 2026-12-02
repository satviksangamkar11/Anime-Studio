"""Fixed Blender previs interpreter: reads validated movement.json and renders 9:16 previs + 3 stills."""
import json
import math
import pathlib
import sys

import bpy

HEIGHT_Z = {"low": 0.8, "eye": 1.6, "high": 2.8}


def _parse_args():
    if "--" not in sys.argv:
        raise SystemExit("Usage: blender -b --python previs_from_movement.py -- <movement.json> <out_dir>")
    idx = sys.argv.index("--")
    args = sys.argv[idx + 1 :]
    if len(args) != 2:
        raise SystemExit("Expected exactly 2 arguments: movement.json and out_dir")
    return pathlib.Path(args[0]), pathlib.Path(args[1])


def _reset_scene(fps, frames):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.fps = int(fps)
    scene.frame_start = 1
    scene.frame_end = int(frames)
    scene.render.resolution_x = 540
    scene.render.resolution_y = 960
    scene.render.resolution_percentage = 100
    return scene


def _build_clip(clip, fps, out_dir):
    cid = clip["id"]
    frames = int(clip["frames"])
    scene = _reset_scene(fps, frames)

    # Ground plane
    bpy.ops.mesh.primitive_plane_add(size=24.0, location=(0.0, 0.0, 0.0))

    # Proxy characters
    for ch in clip["characters"]:
        sx, sy = float(ch["start"][0]), float(ch["start"][1])
        ex, ey = float(ch["end"][0]), float(ch["end"][1])
        bpy.ops.mesh.primitive_cylinder_add(radius=0.35, depth=1.6, location=(sx, sy, 0.8))
        obj = bpy.context.active_object
        obj.name = f"char_{ch['key']}"
        obj.keyframe_insert(data_path="location", frame=1)
        if ch["path"] == "arc":
            mid_f = max(2, frames // 2)
            mx = (sx + ex) / 2.0
            my = (sy + ey) / 2.0 + 1.0
            obj.location = (mx, my, 0.8)
            obj.keyframe_insert(data_path="location", frame=mid_f)
        obj.location = (ex, ey, 0.8)
        obj.keyframe_insert(data_path="location", frame=frames)

    # Camera
    cam_cfg = clip["camera"]
    cz = HEIGHT_Z.get(cam_cfg["height"], 1.6)
    bpy.ops.object.camera_add(location=(0.0, -7.0, cz), rotation=(math.radians(82.0), 0.0, 0.0))
    cam = bpy.context.active_object
    scene.camera = cam

    sf = max(1, int(cam_cfg["start_frame"]) + 1)
    ef = min(frames, max(sf + 1, int(cam_cfg["end_frame"])))
    cam.keyframe_insert(data_path="location", frame=sf)
    cam.keyframe_insert(data_path="rotation_euler", frame=sf)

    move = cam_cfg["move"]
    if move == "push_in":
        cam.location.y = -4.5
    elif move == "pull_out":
        cam.location.y = -9.5
    elif move == "pan_left":
        cam.rotation_euler.z = math.radians(15.0)
    elif move == "pan_right":
        cam.rotation_euler.z = math.radians(-15.0)
    elif move == "orbit_left":
        cam.location.x = -3.0
        cam.rotation_euler.z = math.radians(-20.0)
    elif move == "orbit_right":
        cam.location.x = 3.0
        cam.rotation_euler.z = math.radians(20.0)
    cam.keyframe_insert(data_path="location", frame=ef)
    cam.keyframe_insert(data_path="rotation_euler", frame=ef)

    # Render 3 stills (start, middle, end)
    still_frames = [1, max(1, frames // 2), frames]
    scene.render.image_settings.file_format = "JPEG"
    for i, fnum in enumerate(still_frames):
        scene.frame_set(fnum)
        scene.render.filepath = str(out_dir / f"clip_{cid}_still_{i}.jpg")
        bpy.ops.render.render(write_still=True)

    # Render previs MP4
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.filepath = str(out_dir / f"clip_{cid}_previs.mp4")
    bpy.ops.render.render(animation=True)


def main():
    movement_path, out_dir = _parse_args()
    out_dir.mkdir(parents=True, exist_ok=True)
    data = json.loads(movement_path.read_text(encoding="utf-8"))
    fps = int(data["fps"])
    for clip in data["clips"]:
        _build_clip(clip, fps, out_dir)


if __name__ == "__main__":
    main()

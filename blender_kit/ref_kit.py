"""Blender 5.2.3 headless reference clip for one Reel 3 unit (Workbench, flat clay look).

Run: blender.exe -b -P ref_kit.py -- --unit units/016A.json --out frames --frames first|last|all|N
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys

import bpy

# radius, z-scale of body, tilt in degrees (BOW is tilted from the feet)
SHAPES = {"STAND": (0.20, 1.0, 0), "SEATED": (0.28, 1.0, 0), "BOW": (0.20, 1.0, -30),
          "GODDESS_LION": (0.20, 1.0, 0), "GODDESS_LION_GRAND": (0.20, 1.0, 0), "OTS_BLOB": (0.35, 1.0, 0),
          "KNEEL": (0.20, 1.0, 0), "KNEEL_BOW": (0.20, 1.0, -30)}  # KNEEL: humble, on the knees; KNEEL_BOW leans from the knees


def hex_rgba(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (1.0,)


def link(ob):
    bpy.context.scene.collection.objects.link(ob)
    return ob


def add_floor():
    big = 12.0
    w = 0.012
    ob = link(bpy.data.objects.new("floor", bpy.data.meshes.new("floor")))
    ob.data.from_pydata([(-big, -big, 0), (big, -big, 0), (big, big, 0), (-big, big, 0)], [], [(0, 1, 2, 3)])
    ob.color = hex_rgba("#B0B0B0")
    verts, faces = [], []
    for i in range(-12, 13):  # grid lines, 1 m apart, thin quads just above the floor
        c = float(i)
        for quad in (((c - w, -big), (c + w, -big), (c + w, big), (c - w, big)),
                     ((-big, c - w), (big, c - w), (big, c + w), (-big, c + w))):
            n = len(verts)
            verts += [(x, y, 0.003) for x, y in quad]
            faces.append((n, n + 1, n + 2, n + 3))
    grid = link(bpy.data.objects.new("grid", bpy.data.meshes.new("grid")))
    grid.data.from_pydata(verts, [], faces)
    grid.color = hex_rgba("#404040")


def scale_curve(f, s0, s1, done):
    """Round 21: ease-in-out (smoothstep) from s0 at frame 0 to s1 at frame done, held after."""
    t = min(max(f / float(done), 0.0), 1.0)
    return s0 + (s1 - s0) * t * t * (3 - 2 * t)


def add_standin(s, last):
    radius, zscale, tilt = SHAPES[s["shape"]]
    kneel = s["shape"].startswith("KNEEL")
    root = link(bpy.data.objects.new(s["name"], None))
    root.location = (s["x"], s["y"], s["base_z"])  # feet height from gen_units (pack centre Z=1.0 rule)
    root.rotation_euler = (math.radians(0 if kneel else tilt), 0.0, 0.0)  # kneel: lean is on the torso pivot
    # round 20: uniform scale (radius, lion body and height together); round 21: scale_start -> scale_end, eased, about the feet
    s0, s1 = s.get("scale_start", s.get("scale", 1.0)), s.get("scale_end", s.get("scale", 1.0))
    done = s.get("scale_done_frame", last)
    root.scale = (s0,) * 3
    if s0 != s1:
        frm = s.get("scale_from_frame", 0)  # round 25: growth starts at this frame (scale s0 before it)
        for f in range(done + 1):
            root.scale = (scale_curve(max(f - frm, 0), s0, s1, done - frm),) * 3
            root.keyframe_insert("scale", frame=f)
    # round 23: optional tilt_keys [[frame, deg], ...] (keyed rotation, held after the last key), e.g. bow then rise
    for f, deg in s.get("tilt_keys", []):
        root.rotation_euler = (math.radians(deg), 0.0, 0.0)
        root.keyframe_insert("rotation_euler", frame=f)
    rgba = hex_rgba(s["colour"])
    h = s["height"]
    grand = s["shape"] == "GODDESS_LION_GRAND"  # round 23: lower, narrower lion (35 % of height), larger rider
    z0 = 1.1 if s["shape"] == "GODDESS_LION" else (0.35 * h if grand else 0.0)
    if kneel:
        z0 = 0.22  # knee height: legs block on the floor, torso starts on the knees
    hr = 0.18 if grand else 0.12  # head radius (GRAND: 1.5x)
    body = (0.45 * h if grand else h - 2 * hr - z0) * zscale  # GRAND: torso about 45 % of height
    parts = []  # (object, scale, parent)
    top, base = root, 0.0
    if kneel:  # pivot at the knees: torso (and head) lean from here for KNEEL_BOW
        pivot = link(bpy.data.objects.new("knees", None))
        pivot.parent = root
        pivot.location = (0, 0, z0)
        pivot.rotation_euler = (math.radians(tilt), 0.0, 0.0)
        top, base = pivot, z0
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.1, z0 / 2))  # folded legs: 0.5 x 0.6 x 0.22
        parts.append((bpy.context.active_object, (0.5, 0.6, z0), root))
    elif z0:  # lion body: 0.8 wide (X) x 2.0 long (Y, facing camera) x 1.1 high, under the rider
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, z0 / 2))
        parts.append((bpy.context.active_object, (0.8, 2.0, z0), root))
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=body, location=(0, 0, z0 + body / 2 - base))
    parts.append((bpy.context.active_object, (1, 1, 1), top))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=hr, location=(0, 0, z0 + body + hr - base))
    parts.append((bpy.context.active_object, (1, 1, 1), top))
    for ob, scale, parent in parts:
        ob.scale = scale
        ob.parent = parent
        ob.color = rgba


def add_camera(u):
    scn = bpy.context.scene
    tgt = link(bpy.data.objects.new("target", None))
    cd = bpy.data.cameras.new("cam")
    cd.lens = u["lens"]
    cd.sensor_width = 36.0  # portrait: sensor fit AUTO maps 36 mm to the long (height) side
    cam = link(bpy.data.objects.new("cam", cd))
    scn.camera = cam
    end = u["lock_frame"] if u["lock_frame"] is not None else u["kept_frames"] - 1
    for ob, a, b in ((cam, "cam_start", "cam_end"), (tgt, "target_start", "target_end")):
        ob.location = u[a]
        ob.keyframe_insert("location", frame=0)
        ob.location = u[b]
        ob.keyframe_insert("location", frame=end)
    for f, c, t in u.get("cam_keys", []):  # round 25: extra keyed camera/target positions, linear between keys
        cam.location = c
        cam.keyframe_insert("location", frame=f)
        tgt.location = t
        tgt.keyframe_insert("location", frame=f)
    con = cam.constraints.new("TRACK_TO")
    con.target = tgt
    con.track_axis = "TRACK_NEGATIVE_Z"
    con.up_axis = "UP_Y"


def setup(u):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scn = bpy.context.scene
    r = scn.render
    r.engine = "BLENDER_WORKBENCH"
    r.resolution_x, r.resolution_y, r.resolution_percentage = 768, 1344, 100
    r.fps, r.fps_base = 24, 1.0
    r.image_settings.file_format = "PNG"
    sh = scn.display.shading
    sh.light, sh.color_type, sh.background_type = "FLAT", "OBJECT", "WORLD"
    scn.world = bpy.data.worlds.new("bg")
    scn.world.color = (0.85, 0.85, 0.85)
    scn.frame_start, scn.frame_end = 0, u["render_frames"] - 1
    add_floor()
    if u.get("dais"):  # low neutral block under the seated stand-in
        d = u["dais"]
        bpy.ops.mesh.primitive_cube_add(size=1, location=(d["x"], d["y"], d["h"] / 2))
        dais = bpy.context.active_object
        dais.scale = (d["w"], d["d"], d["h"])
        dais.color = hex_rgba("#7A6E62")
    for s in u["standins"]:
        add_standin(s, u["kept_frames"] - 1)
    add_camera(u)


def pick(mode, u):
    if mode == "first":
        return [0]
    if mode == "last":
        return [u["kept_frames"] - 1]
    if mode == "all":
        return list(range(u["render_frames"]))
    return list(range(int(mode)))


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--unit", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--frames", default="all")
    a = p.parse_args(argv)
    a.unit, a.out = os.path.abspath(a.unit), os.path.abspath(a.out)  # Blender's cwd is not ours
    u = json.load(open(a.unit, encoding="utf-8"))
    setup(u)
    os.makedirs(a.out, exist_ok=True)
    scn = bpy.context.scene
    for f in pick(a.frames, u):
        scn.frame_set(f)
        scn.render.filepath = os.path.join(a.out, "%s_%03d.png" % (u["id"], f))
        bpy.ops.render.render(write_still=True)
    if a.frames == "all":
        if not shutil.which("ffmpeg"):
            sys.exit("ffmpeg not on PATH")
        pattern = os.path.join(a.out, u["id"] + "_%03d.png")
        mp4 = os.path.join(a.out, u["id"] + ".mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-framerate", "24", "-start_number", "0",
                        "-i", pattern, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "24", mp4],
                       check=True, capture_output=True)


if __name__ == "__main__":
    main()

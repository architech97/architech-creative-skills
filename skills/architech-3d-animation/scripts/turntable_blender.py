"""Headless Blender turntable: eased 360-degree orbit around an object.

    blender -b scene.blend -P turntable_blender.py -- --object Chair --frames 120 --out //turntable/frame_
    blender -b scene.blend -P turntable_blender.py -- --frames 48 --samples 32 --res 50   (quick preview)

Uses the named object, or the active or first mesh. Adds a camera parented to an
empty that spins once with smooth ease-in and ease-out, a simple three-point
light rig, and renders a numbered PNG sequence. Run a short preview first.
"""
import argparse
import math
import sys

import bpy
from mathutils import Vector


def parse():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--object")
    ap.add_argument("--frames", type=int, default=120)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--lens", type=float, default=50.0)
    ap.add_argument("--elevation", type=float, default=15.0, help="camera angle above the horizon, degrees")
    ap.add_argument("--samples", type=int, default=128)
    ap.add_argument("--res", type=int, default=100, help="resolution percentage")
    ap.add_argument("--out", default="//turntable/frame_")
    return ap.parse_args(argv)


def pick_object(name):
    if name:
        obj = bpy.data.objects.get(name)
        if obj is None:
            raise SystemExit(f"object {name!r} not found")
        return obj
    active = bpy.context.view_layer.objects.active
    if active is not None and active.type == "MESH":
        return active
    for obj in bpy.context.scene.objects:
        if obj.type == "MESH":
            return obj
    raise SystemExit("no mesh object in the scene")


def bounds(obj):
    corners = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    lo = Vector((min(c.x for c in corners), min(c.y for c in corners), min(c.z for c in corners)))
    hi = Vector((max(c.x for c in corners), max(c.y for c in corners), max(c.z for c in corners)))
    return (lo + hi) / 2, (hi - lo).length / 2


def add_light(name, kind, energy, loc, centre):
    data = bpy.data.lights.new(name, kind)
    data.energy = energy
    if kind == "AREA":
        data.size = 2.0
    light = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(light)
    light.location = loc
    direction = centre - light.location
    light.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    return light


def main():
    a = parse()
    scene = bpy.context.scene
    obj = pick_object(a.object)
    centre, radius = bounds(obj)

    pivot = bpy.data.objects.new("TurntablePivot", None)
    scene.collection.objects.link(pivot)
    pivot.location = centre

    cam_data = bpy.data.cameras.new("TurntableCam")
    cam_data.lens = a.lens
    cam = bpy.data.objects.new("TurntableCam", cam_data)
    scene.collection.objects.link(cam)
    fov = 2 * math.atan(cam_data.sensor_width / (2 * a.lens))
    dist = radius / math.sin(fov / 2) * 1.15
    el = math.radians(a.elevation)
    cam.parent = pivot
    cam.location = Vector((0, -dist * math.cos(el), dist * math.sin(el)))
    track = cam.constraints.new("TRACK_TO")
    track.target = pivot
    track.track_axis = "TRACK_NEGATIVE_Z"
    track.up_axis = "UP_Y"
    scene.camera = cam

    scene.frame_start, scene.frame_end = 1, a.frames
    scene.render.fps = a.fps
    pivot.rotation_euler = (0, 0, 0)
    pivot.keyframe_insert("rotation_euler", index=2, frame=1)
    pivot.rotation_euler = (0, 0, 2 * math.pi)
    pivot.keyframe_insert("rotation_euler", index=2, frame=a.frames + 1)
    if pivot.animation_data and pivot.animation_data.action:
        for fc in pivot.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "SINE"
                kp.easing = "EASE_IN_OUT"

    r = radius * 3
    add_light("Key", "AREA", 400 * radius ** 2, centre + Vector((r, -r, r)), centre)
    add_light("Fill", "AREA", 120 * radius ** 2, centre + Vector((-r, -r * 0.6, r * 0.5)), centre)
    add_light("Rim", "AREA", 250 * radius ** 2, centre + Vector((0, r, r * 0.8)), centre)

    scene.render.engine = "CYCLES"
    scene.cycles.samples = a.samples
    scene.cycles.use_denoising = True
    scene.render.resolution_percentage = a.res
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = a.out
    print(f"turntable: {obj.name}, {a.frames} frames, camera distance {dist:.2f}")
    bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    main()

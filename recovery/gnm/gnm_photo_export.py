"""CPU-only GNM photo-to-mesh, using Google GNM's documented predictor API.
Use only authorized local photos; this tool does not upload inputs.
Default photo is Google's bundled synthetic sample.
"""
import argparse, os, time, hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
os.environ["GNM_CACHE_DIR"]=str(root/"model_cache")
os.environ["GNM_PREDICTION_CACHE_DIR"]=str(root/"model_cache"/"prediction")
os.environ["HF_HUB_DISABLE_TELEMETRY"]="1"
os.environ["CUDA_VISIBLE_DEVICES"]="-1"
os.environ["JAX_PLATFORMS"]="cpu"
os.environ["TF_CPP_MIN_LOG_LEVEL"]="2"
os.environ["OMP_NUM_THREADS"]="4"
parser=argparse.ArgumentParser()
parser.add_argument("image", nargs="?", type=Path, default=root/"gnm"/"prediction"/"fitter"/"sample_data"/"single_image"/"image_01.jpg")
parser.add_argument("--output",type=Path,default=None)
parser.add_argument("--landmarks-only",action="store_true")
a=parser.parse_args()
if not a.image.is_file(): parser.error("local image not found")
if a.output is None: a.output=root/"output"/("GNM_"+a.image.stem)
cache=root/"model_cache"/"prediction"/"v4_0"
for d in [cache/"landmarks"/"head"/"edge_xxs"] + ([] if a.landmarks_only else [cache/"gmr"/"head"/"vit_large"]):
    for f in ("metadata.json","model.tflite"):
        if not (d/f).is_file(): raise RuntimeError(f"Model not fully downloaded: {d/f}")
# Refuse missing/changed weights and output collisions; use upstream cache only.
def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()
verified=[(cache/"landmarks"/"head"/"edge_xxs"/"model.tflite","3bc19356b095dd4973e9781c771eb0838787f7dc5c3e1544b56c7670d01cb174")]
if not a.landmarks_only:
    verified.extend([
        (cache/"gmr"/"head"/"vit_large"/"model.tflite","6ad55f8ce0404940b7ac1da758ec7a663f7b433de20f6d3146c41506ddf7e877"),
        (root/"model_cache"/"v4_0"/"gnm_head.npz","89bfb586614cf9baf7afbbe552877d6e96ea9d1877117fb8d01ebca0b0a2fc44")
    ])
for file,expected in verified:
    if not file.is_file() or digest(file)!=expected:
        raise RuntimeError(f"Missing or changed model checkpoint: {file}")
suffixes=["_Landmarks.png","_Landmarks.npz"]
if not a.landmarks_only: suffixes += ["_Neutral.obj","_CameraPosed.obj","_Coefficients.npz"]
for suffix in suffixes:
    if a.output.with_name(a.output.name+suffix).exists():
        raise FileExistsError("Choose a new output prefix; existing outputs are preserved.")
import numpy as np
import trimesh
from PIL import Image,ImageDraw
from gnm.prediction.models import catalog
from gnm.prediction.predictors import landmarks,gmr
from gnm.prediction.predictors.backends.tflite import TFLiteOptions
from gnm.prediction.predictors.core import camera
from gnm.prediction.predictors.detectors import iterative_detector
from gnm.shape import gnm_numpy
t=time.monotonic()
img=np.array(Image.open(a.image).convert("RGB"))
h,w=img.shape[:2]
a.output.parent.mkdir(parents=True,exist_ok=True)
version=gnm_numpy.GNMMajorVersion.V4
variant=gnm_numpy.GNMVariant.HEAD
lm=landmarks.LandmarkModel.from_remote(version=version,variant=variant,preset=catalog.LandmarkModelPreset.EDGE_XXS, backend_options=TFLiteOptions(accelerator="cpu",num_threads=2))
detector=iterative_detector.IterativeDetector(model=lm)
boxes=detector.predict_from_image(img)
assert len(boxes)>0,"No face found"
roi=lm.roi_from_box(boxes[0])
prediction=lm.predict_from_image(img,roi=roi)
coords=np.asarray(prediction.image_coordinates[0])
sigmas=np.asarray(prediction.image_sigmas[0])
assert coords.shape==(729,2) and np.isfinite(coords).all()
annotated=Image.fromarray(img); draw=ImageDraw.Draw(annotated)
for x,y in coords: draw.ellipse((x-1,y-1,x+1,y+1),fill=(0,255,100))
annotated.save(a.output.with_name(a.output.name+"_Landmarks.png"))
np.savez_compressed(a.output.with_name(a.output.name+"_Landmarks.npz"),coordinates=coords,sigmas=sigmas)
print(f"GNM GLR CPU OK: 729 finite landmarks in {time.monotonic()-t:.1f}s",flush=True)
if not a.landmarks_only:
    if hasattr(lm,"close"): lm.close()
    mesh_model=gmr.GMRModel.from_remote(version=version,variant=variant,preset=catalog.GMRModelPreset.VIT_LARGE,signature="inference_with_camera_to_image",backend_options=TFLiteOptions(accelerator="cpu",num_threads=2))
    roi=mesh_model.roi_from_box(boxes[0])
    intrinsics=camera.PinholeIntrinsics.from_image_sizes([(w,h)])
    p=mesh_model.predict_from_rois([img],[roi],camera_to_image=intrinsics.crop([roi]))
    iden=np.asarray(p.identity[0]); expr=np.asarray(p.expression[0]); rot=np.asarray(p.rotations[0]); trans=np.asarray(p.translation[0])
    assert all(np.isfinite(x).all() for x in [iden,expr,rot,trans])
    if hasattr(mesh_model,"close"): mesh_model.close()
    shape=gnm_numpy.GNM.from_remote(version=version,variant=variant)
    faces=np.asarray(shape.triangles)
    neutral=np.asarray(shape(identity=iden,expression=np.zeros_like(expr),rotations=np.zeros_like(rot),translation=np.zeros_like(trans)))
    posed=np.asarray(shape(identity=iden,expression=expr,rotations=rot,translation=trans))
    for label,v in [("Neutral",neutral),("CameraPosed",posed)]:
        assert v.shape[1]==3 and np.isfinite(v).all()
        assert faces.min()>=0 and faces.max()<len(v)
        file=a.output.with_name(a.output.name+"_"+label+".obj")
        trimesh.Trimesh(vertices=v,faces=faces,process=False).export(file)
        print(f"{label}: {len(v)} vertices, {len(faces)} triangles; {file}",flush=True)
    np.savez_compressed(a.output.with_name(a.output.name+"_Coefficients.npz"),identity=iden,expression=expr,rotations=rot,translation=trans)
    print(f"GNM GMR CPU prediction complete: {time.monotonic()-t:.1f}s",flush=True)

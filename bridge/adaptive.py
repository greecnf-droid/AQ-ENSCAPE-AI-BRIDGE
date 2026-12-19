"""Pure advisory policy. Never writes renderer settings."""
import math

def recommend(fps, target, vram_used, vram_total, quality):
    values=(fps,target,vram_used,vram_total)
    if not all(isinstance(x,(int,float)) and math.isfinite(x) for x in values):
        raise ValueError("invalid telemetry")
    if fps<0 or target<=0 or vram_total<=0 or not 0<=vram_used<=vram_total or quality not in range(4):
        raise ValueError("invalid telemetry")
    pressure=vram_used/vram_total
    if fps<target*.85 or pressure>.92:
        proposed=max(0,quality-1)
    elif fps>target*1.25 and pressure<.7:
        proposed=min(3,quality+1)
    else:
        proposed=quality
    return {"quality":proposed,"apply":False,"reason":"advisory only"}

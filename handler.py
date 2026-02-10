import runpod

def handler(job):
    return {"ok": True, "input": job.get("input")}

runpod.serverless.start({"handler": handler})

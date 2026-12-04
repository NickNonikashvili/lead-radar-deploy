"""Generate the store icon / banner with OpenAI image edits (reference images = existing AFTERSKY concept art)."""
import base64, json, subprocess, sys
A = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Redesign_v3/Art/"
model, size, out, prompt_file = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
refs = sys.argv[5:]
prompt = open(prompt_file).read()
cmd = ["curl", "-s", "--max-time", "600", "https://api.openai.com/v1/images/edits", "-H", "Authorization: Bearer proxy-injected",
       "--form-string", "model=" + model, "--form-string", "prompt=" + prompt, "--form-string", "size=" + size,
       "--form-string", "quality=high", "--form-string", "n=2"]
for r in refs:
    cmd += ["-F", "image[]=@" + A + r]
res = subprocess.run(cmd, capture_output=True, text=True).stdout
try:
    d = json.loads(res)
except Exception:
    print(res[:500]); sys.exit(1)
if "data" not in d:
    print(json.dumps(d)[:800]); sys.exit(1)
for i, x in enumerate(d["data"]):
    open("%s_%d.png" % (out, i), "wb").write(base64.b64decode(x["b64_json"]))
print("ok", out, len(d["data"]), d.get("usage", {}))

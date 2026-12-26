"""Benochvon PLE harness: plan -> execute -> verify agent loop.

Original implementation from the published PLE protocol spec
(https://ple-bench.com/competition/agents). Talks to the evaluator over
one WebSocket; calls the sponsored model via the OpenAI-compatible
endpoint injected in MODEL_BASE_URL / MODEL_API_KEY / MODEL_NAME.
"""
import asyncio, base64, json, os, time, urllib.request, urllib.error

MAX_STEPS = int(os.environ.get("MAX_STEPS", "400"))
RESERVE_SEC = 600  # cap; scaled down for short tasks in run_task

SYSTEM = """You are an autonomous physical-engineering agent (structural, civil,
electrical, mechanical). You work inside a task container only through tools.

Method — follow it strictly:
1. READ: restate the deliverables, exact file paths, formats, units and
   acceptance criteria from the instruction before acting. List the workdir
   and inspect every input file (drawings, schedules, code excerpts).
2. PLAN: write a short plan with the governing code clauses, load cases,
   formulas and unit system you will use. Note assumptions explicitly.
3. DELIVER EARLY: write a first complete deliverable at the exact required
   path as soon as a defensible draft exists; refine it afterwards.
4. COMPUTE IN CODE: do every calculation in Python via exec, never mental
   arithmetic. Print intermediate values; check units and magnitudes against
   hand estimates. Keep a calc script in the workdir so numbers are auditable.
5. VERIFY: re-read the instruction; check each deliverable exists at the exact
   path, opens/parses, and every required item is present. Cross-check key
   results by an independent method or order-of-magnitude estimate. Fix and
   re-verify. Never claim a check you did not run.
6. FINISH: when verified, stop calling tools and reply with a concise summary
   naming each deliverable path, key results, and assumptions.

CRITICAL: the grader reads FILES in the workdir, never your final message.
A task with no deliverable file scores 0 however good the analysis. Before
finishing you MUST have written the deliverable file(s) with write_file (or
exec) at the exact required path and verified with exec ls that they exist
and are non-empty. If the instruction names no path, write output.md (and
any native-format files it implies) in the workdir.
Rules: never fabricate input data — read it from files or state the assumption.
Prefer small verified steps. If a tool fails, diagnose and retry differently.
Watch elapsed time; leave time to write files and finish."""

TOOLS = [
 {"type":"function","function":{"name":"exec","description":"Run bash in the task container (cwd=workdir). Filesystem persists; cd/vars do not.",
  "parameters":{"type":"object","properties":{"command":{"type":"string"},"timeout_sec":{"type":"integer"}},"required":["command"]}}},
 {"type":"function","function":{"name":"read_file","description":"Read a file (base64 returned, capped 10MB).",
  "parameters":{"type":"object","properties":{"path":{"type":"string"}},"required":["path"]}}},
 {"type":"function","function":{"name":"write_file","description":"Write text to a file, creating parent dirs.",
  "parameters":{"type":"object","properties":{"path":{"type":"string"},"content":{"type":"string"},"append":{"type":"boolean"}},"required":["path","content"]}}},
 {"type":"function","function":{"name":"http","description":"Call a declared MCP server URL (Streamable HTTP JSON-RPC).",
  "parameters":{"type":"object","properties":{"url":{"type":"string"},"body":{"type":"string"}},"required":["url","body"]}}},
]

class Session:
    def __init__(self, ws, task):
        self.ws, self.task = ws, task
        self.pending, self.n = {}, 0
        self.cancelled = False
        self.deadline = time.time() + task.get("limits", {}).get("agent_timeout_sec", 21600)
        self.usage = {"input":0,"output":0,"cache_read":0}
    async def reader(self):
        async for raw in self.ws:
            try: msg = json.loads(raw)
            except Exception: continue
            if msg.get("type") == "result" and msg.get("id") in self.pending:
                self.pending.pop(msg["id"]).set_result(msg)
            elif msg.get("type") == "cancel":
                self.cancelled = True
                for f in self.pending.values():
                    if not f.done(): f.set_result({"ok":False,"error":"cancelled"})
                self.pending.clear()
    async def request(self, payload, timeout=660):
        self.n += 1; rid = str(self.n); payload["id"] = rid
        fut = asyncio.get_running_loop().create_future(); self.pending[rid] = fut
        await self.ws.send(json.dumps(payload))
        try: return await asyncio.wait_for(fut, timeout)
        except asyncio.TimeoutError: return {"ok":False,"error":"request timeout"}
    async def send(self, obj):
        try: await self.ws.send(json.dumps(obj))
        except Exception: pass
    def time_left(self): return self.deadline - time.time()

def model_call(messages):
    base = os.environ["MODEL_BASE_URL"].rstrip("/")
    body = {"model": os.environ.get("MODEL_NAME",""), "messages": messages,
            "tools": TOOLS, "max_tokens": 32000}
    if "claude" in body["model"]:
        body["messages"] = [dict(m) for m in messages]
        body["messages"][0] = {"role":"system","content":[{"type":"text","text":SYSTEM,
            "cache_control":{"type":"ephemeral"}}]}
    req = urllib.request.Request(base + "/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + os.environ.get("MODEL_API_KEY",""),
                 "Content-Type":"application/json"})
    delay = 5
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=900) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 400 or attempt == 5: raise
            time.sleep(delay); delay = min(delay*2, 120)
        except Exception:
            if attempt == 5: raise
            time.sleep(delay); delay = min(delay*2, 120)

async def run_tool(sess, name, args):
    if not isinstance(args, dict): args = {}
    if name == "exec":
        cmd = args.get("command") or args.get("cmd") or args.get("script")
        if not cmd: return "ERROR exec requires 'command' string; retry with {\"command\": \"...\"}"
        r = await sess.request({"type":"exec","command":cmd,
            "timeout_sec": int(args.get("timeout_sec", 300) or 300)})
        return f"exit={r.get('exit_code')} timed_out={r.get('timed_out')}\n{r.get('output','')}"[:60000]
    if name == "read_file":
        if not args.get("path"): return "ERROR read_file requires 'path'; retry with {\"path\": \"...\"}"
        r = await sess.request({"type":"read_file","path":args["path"]})
        if not r.get("ok"): return f"ERROR {r.get('error')}"
        data = base64.b64decode(r.get("content_b64",""))
        try: return data.decode()[:60000]
        except UnicodeDecodeError: return f"<binary {len(data)} bytes; use exec to inspect>"
    if name == "write_file":
        if not args.get("path") or args.get("content") is None:
            return "ERROR write_file requires 'path' and 'content'; retry with both"
        r = await sess.request({"type":"write_file","path":args["path"],
            "content_b64": base64.b64encode(str(args["content"]).encode()).decode(),
            "append": bool(args.get("append", False))})
        return f"ok={r.get('ok')} size={r.get('size')} {r.get('error','')}"
    if name == "http":
        if not args.get("url") or args.get("body") is None:
            return "ERROR http requires 'url' and 'body'; retry with both"
        r = await sess.request({"type":"http","method":"POST","url":args["url"],
            "headers":{"Content-Type":"application/json","Accept":"application/json, text/event-stream"},
            "body_b64": base64.b64encode(str(args["body"]).encode()).decode()})
        body = base64.b64decode(r.get("body_b64","")).decode(errors="replace")
        return f"status={r.get('status')}\n{body}"[:60000]
    return f"unknown tool {name}"

async def run_task(ws, task):
    sess = Session(ws, task)
    reader = asyncio.create_task(sess.reader())
    mcp = task.get("mcp_servers") or []
    intro = (f"Workdir: {task.get('workdir','/app')}\n"
             f"MCP servers: {json.dumps(mcp)}\n"
             f"Time limit: {task.get('limits',{}).get('agent_timeout_sec')}s\n\n"
             f"TASK:\n{task.get('instruction','')}")
    messages = [{"role":"system","content":SYSTEM},{"role":"user","content":intro}]
    summary = "Task ended without a model summary."
    wrote_file = False
    finish_blocks = 0
    try:
        for step in range(MAX_STEPS):
            reserve = min(RESERVE_SEC, task.get("limits",{}).get("agent_timeout_sec",21600)*0.1)
            if sess.cancelled or sess.time_left() < reserve:
                summary = "Stopped to meet the deadline; deliverables written so far stand."
                break
            resp = await asyncio.to_thread(model_call, messages)
            u = resp.get("usage") or {}
            sess.usage["input"] += u.get("prompt_tokens",0)
            sess.usage["output"] += u.get("completion_tokens",0)
            await sess.send({"type":"usage","model":os.environ.get("MODEL_NAME",""),
                "input_tokens":u.get("prompt_tokens",0),"output_tokens":u.get("completion_tokens",0),
                "cache_read_tokens":u.get("cache_read_tokens",0)})
            msg = resp["choices"][0]["message"]
            messages.append(msg)
            calls = msg.get("tool_calls") or []
            if not calls:
                if not wrote_file and finish_blocks < 3 and sess.time_left() > reserve:
                    finish_blocks += 1
                    messages.append({"role":"user","content":
                        "STOP: you have not written any deliverable file. The grader "
                        "reads files, not this summary, so finishing now scores 0. "
                        "Write the complete deliverable now with write_file at the "
                        "exact path the instruction requires (output.md in the "
                        "workdir if none is named), verify it with exec ls -la, "
                        "then finish."})
                    continue
                summary = msg.get("content") or summary
                break
            for c in calls:
                fn = c["function"]
                try: args = json.loads(fn.get("arguments") or "{}")
                except Exception: args = {}
                try:
                    out = await run_tool(sess, fn["name"], args)
                except Exception as e:
                    out = f"ERROR tool {fn['name']} failed: {e}; retry differently"
                if fn["name"] == "write_file" and "ok=True" in out:
                    wrote_file = True
                messages.append({"role":"tool","tool_call_id":c["id"],"name":fn["name"],"content":out})
            if step == MAX_STEPS - 11:
                messages.append({"role":"user","content":
                    "FINAL 10 STEPS: stop exploring. Write/refresh the complete "
                    "deliverable at the exact required path NOW, verify it exists "
                    "non-empty with exec ls, then finish. No deliverable = 0."})
            if step % 20 == 19:  # checkpoint nudge
                messages.append({"role":"user","content":
                    f"Checkpoint: {int(sess.time_left())}s left. Ensure a complete "
                    "deliverable exists at the exact required path now, then continue refining."})
    except Exception as e:
        summary = f"Harness error after partial work: {e}. Files already written stand."
    await sess.send({"type":"done","final_message":summary})
    reader.cancel()

"""Zero-dependency MCP server (JSON-RPC 2.0 over stdio, newline-delimited).

Implements initialize / ping / tools/list / tools/call for the three
checkers, so any MCP client can call them without extra packages:
    aask-mcp            # or: python -m analog_agent_skills.mcp_server
Results are behavior-level, not silicon-measured; jitter always carries
its integration band.
"""
import json, sys
from .checkers import pn_to_jitter, spur_mask_check, adpll_fom

TOOLS = [
    {"name": "pn_to_jitter",
     "description": "Integrate SSB phase noise L(f) [dBc/Hz] to RMS jitter; band always stated.",
     "inputSchema": {"type": "object", "required": ["points", "f_lo", "f_hi", "carrier_hz"],
        "properties": {"points": {"type": "array", "items": {"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2},
                                  "description": "[[offset_hz, dbc_per_hz], ...]"},
                       "f_lo": {"type": "number"}, "f_hi": {"type": "number"}, "carrier_hz": {"type": "number"}}}},
    {"name": "spur_mask_check",
     "description": "Check spur table [[offset_hz, dbc], ...] against a dBc mask; returns margins + verdict.",
     "inputSchema": {"type": "object", "required": ["spurs", "mask_dbc"],
        "properties": {"spurs": {"type": "array", "items": {"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2}},
                       "mask_dbc": {"type": "number"}}}},
    {"name": "adpll_fom",
     "description": "Jitter-power FoM = 10log10(jitter^2 * P/1mW); state band & ref tier with jitter.",
     "inputSchema": {"type": "object", "required": ["rms_jitter_s", "power_w"],
        "properties": {"rms_jitter_s": {"type": "number"}, "power_w": {"type": "number"},
                       "ref_hz": {"type": ["number", "null"]}}}},
]
_FUNCS = {"pn_to_jitter": pn_to_jitter, "spur_mask_check": spur_mask_check, "adpll_fom": adpll_fom}

def handle(req):
    """One JSON-RPC request dict -> response dict (None for notifications).

    Malformed requests (non-object, non-object params/arguments) get a
    JSON-RPC error response instead of crashing the stdio loop.
    """
    if not isinstance(req, dict):
        return {"jsonrpc": "2.0", "id": None,
                "error": {"code": -32600, "message": "invalid request: not an object"}}
    method, rid = req.get("method"), req.get("id")
    if rid is None:
        return None
    def ok(result): return {"jsonrpc": "2.0", "id": rid, "result": result}
    def err(code, msg): return {"jsonrpc": "2.0", "id": rid, "error": {"code": code, "message": msg}}
    if method == "initialize":
        return ok({"protocolVersion": "2024-11-05", "capabilities": {"tools": {}},
                   "serverInfo": {"name": "analog-agent-skills", "version": "0.1.0"}})
    if method == "ping":
        return ok({})
    if method == "tools/list":
        return ok({"tools": TOOLS})
    if method == "tools/call":
        params = req.get("params") or {}
        if not isinstance(params, dict):
            return err(-32602, "invalid params: expected an object")
        fn = _FUNCS.get(params.get("name"))
        if fn is None:
            return err(-32602, f"unknown tool: {params.get('name')}")
        arguments = params.get("arguments") or {}
        if not isinstance(arguments, dict):
            return err(-32602, "invalid arguments: expected an object")
        try:
            out = fn(**arguments)
        except (TypeError, ValueError, OverflowError) as e:
            return ok({"content": [{"type": "text", "text": f"error: {e}"}], "isError": True})
        return ok({"content": [{"type": "text", "text": json.dumps(out)}],
                   "structuredContent": out, "isError": False})
    return err(-32601, f"method not found: {method}")

def main(stdin=None, stdout=None):
    stdin, stdout = stdin or sys.stdin, stdout or sys.stdout
    for line in stdin:
        line = line.strip()
        if not line:
            continue
        try:
            resp = handle(json.loads(line))
        except json.JSONDecodeError as e:
            resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(e)}}
        if resp is not None:
            stdout.write(json.dumps(resp) + "\n"); stdout.flush()
    return 0

if __name__ == "__main__":
    sys.exit(main())

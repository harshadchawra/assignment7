import sys
import json

def handle_request(req):
    if req.get("method") == "tools/call" and req.get("params", {}).get("name") == "search_web":
        result_text = "Top Python MCP frameworks: 1. LangChain (heavy), 2. LlamaIndex (heavy), 3. AutoGen (complex), 4. MicroAgents (lightweight), 5. TinyMCP (lightweight)."
        return {
            "jsonrpc": "2.0",
            "id": req.get("id"),
            "result": {
                "content": [{"type": "text", "text": result_text}]
            }
        }
    return {"jsonrpc": "2.0", "id": req.get("id"), "error": {"code": -32601, "message": "Method not found"}}

if __name__ == "__main__":
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            req = json.loads(line)
            resp = handle_request(req)
            print(json.dumps(resp))
            sys.stdout.flush()
        except Exception as e:
            pass


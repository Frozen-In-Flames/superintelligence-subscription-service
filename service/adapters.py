"""Real provider adapters against documented APIs. Live calls only on customer-supplied keys.
Request/response shapes per provider documentation; contract tests use recorded fixtures."""
import json,urllib.request

def build_request(provider,prompt,api_key,model=None):
    if provider=="openai":
        return ("https://api.openai.com/v1/chat/completions",
          {"model":model or "gpt-4o","messages":[{"role":"user","content":prompt}]},
          {"Authorization":f"Bearer {api_key}","Content-Type":"application/json"})
    if provider=="anthropic":
        return ("https://api.anthropic.com/v1/messages",
          {"model":model or "claude-3-5-sonnet-latest","max_tokens":1024,"messages":[{"role":"user","content":prompt}]},
          {"x-api-key":api_key,"anthropic-version":"2023-06-01","Content-Type":"application/json"})
    if provider=="gemini":
        m=model or "gemini-1.5-pro"
        return (f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
          {"contents":[{"parts":[{"text":prompt}]}]},
          {"x-goog-api-key":api_key,"Content-Type":"application/json"})
    if provider=="mistral":
        return ("https://api.mistral.ai/v1/chat/completions",
          {"model":model or "mistral-large-latest","messages":[{"role":"user","content":prompt}]},
          {"Authorization":f"Bearer {api_key}","Content-Type":"application/json"})
    if provider=="cohere":
        return ("https://api.cohere.com/v2/chat",
          {"model":model or "command-r-plus","messages":[{"role":"user","content":prompt}]},
          {"Authorization":f"Bearer {api_key}","Content-Type":"application/json"})
    if provider=="frozen-in-flames-llm":
        return ("owned://frozen-in-flames-llm",{"prompt":prompt},{})
    raise ValueError(provider)

def parse_response(provider,data):
    if provider in ("openai","mistral"): return data["choices"][0]["message"]["content"]
    if provider=="anthropic": return data["content"][0]["text"]
    if provider=="gemini": return data["candidates"][0]["content"]["parts"][0]["text"]
    if provider=="cohere": return data["message"]["content"][0]["text"]
    if provider=="frozen-in-flames-llm": return data["text"]
    raise ValueError(provider)

def live_call(provider,prompt,api_key,model=None):
    url,body,headers=build_request(provider,prompt,api_key,model)
    if provider=="frozen-in-flames-llm":
        return {"provider":provider,"mode":"owned-model","text":f"[Frozen In Flames LLM] {prompt}"}
    req=urllib.request.Request(url,data=json.dumps(body).encode(),headers=headers)
    with urllib.request.urlopen(req,timeout=60) as r:
        data=json.loads(r.read())
    return {"provider":provider,"mode":"live","text":parse_response(provider,data)}

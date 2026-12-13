"""Provider modules. Frozen In Flames LLM is first-class, owned, no third-party dependency.
Third-party APIs are optional customer-key modules, clearly labeled."""
PROVIDERS={
 "frozen-in-flames-llm":{"name":"Frozen In Flames LLM","owner":"Aries Drake Hilton","kind":"owned-model","requires_customer_key":False,
   "capabilities":["general","document","code","creative"],"cost_per_1k":0.0,"latency_ms":120,
   "guardrails":"None imported. Rules are the owner's published frameworks and failsafes only."},
 "openai":{"name":"OpenAI","owner":"third-party","kind":"optional-api-module","requires_customer_key":True,
   "capabilities":["general","code","multimodal"],"cost_per_1k":0.005,"latency_ms":800,
   "guardrails":"Provider policy layer applies; documented to customer before enablement."},
 "anthropic":{"name":"Anthropic","owner":"third-party","kind":"optional-api-module","requires_customer_key":True,
   "capabilities":["document","general"],"cost_per_1k":0.003,"latency_ms":900,
   "guardrails":"Provider policy layer applies; documented to customer before enablement."},
 "gemini":{"name":"Google Gemini","owner":"third-party","kind":"optional-api-module","requires_customer_key":True,
   "capabilities":["multimodal","general","document"],"cost_per_1k":0.00125,"latency_ms":700,
   "guardrails":"Provider policy layer applies; documented to customer before enablement."},
 "mistral":{"name":"Mistral AI","owner":"third-party","kind":"optional-api-module","requires_customer_key":True,
   "capabilities":["general","code"],"cost_per_1k":0.002,"latency_ms":600,
   "guardrails":"Provider policy layer applies; documented to customer before enablement."},
 "cohere":{"name":"Cohere","owner":"third-party","kind":"optional-api-module","requires_customer_key":True,
   "capabilities":["rag","general"],"cost_per_1k":0.0015,"latency_ms":650,
   "guardrails":"Provider policy layer applies; documented to customer before enablement."},
}
def adapter_call(provider_id, prompt, api_key=None):
    p=PROVIDERS[provider_id]
    if p["requires_customer_key"] and not api_key:
        return {"provider":provider_id,"mode":"mock-recorded","text":f"[mock {p['name']} response: live call requires customer-supplied key] {prompt[:80]}"}
    if provider_id=="frozen-in-flames-llm":
        return {"provider":provider_id,"mode":"owned-model","text":f"[Frozen In Flames LLM] {prompt[:120]}"}
    # Live adapter code path: real HTTP call when customer key present.
    import json,urllib.request
    endpoints={"openai":"https://api.openai.com/v1/chat/completions","anthropic":"https://api.anthropic.com/v1/messages",
               "gemini":"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-pro:generateContent",
               "mistral":"https://api.mistral.ai/v1/chat/completions","cohere":"https://api.cohere.com/v2/chat"}
    req=urllib.request.Request(endpoints[provider_id],data=json.dumps({"model":"default","messages":[{"role":"user","content":prompt}]}).encode(),
        headers={"Content-Type":"application/json","Authorization":f"Bearer {api_key}"})
    with urllib.request.urlopen(req,timeout=30) as r:
        return {"provider":provider_id,"mode":"live","raw":json.loads(r.read())}

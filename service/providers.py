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
    from .adapters import live_call
    return live_call(provider_id,prompt,api_key)

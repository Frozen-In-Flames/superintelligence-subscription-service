from .providers import PROVIDERS, adapter_call
class Router:
    def __init__(self): self.meter=[]; self.audit=[]
    def route(self, tenant, task, prompt, enabled, keys=None, prefer_owned=True):
        keys=keys or {}
        cands=[pid for pid in enabled if task in PROVIDERS[pid]["capabilities"]]
        if not cands: raise ValueError(f"no enabled provider for task {task}")
        # Owned model first when capable and preferred; else lowest cost*latency score.
        if prefer_owned and "frozen-in-flames-llm" in cands:
            chosen="frozen-in-flames-llm"
        else:
            chosen=min(cands,key=lambda pid: PROVIDERS[pid]["cost_per_1k"]*1000+PROVIDERS[pid]["latency_ms"]/1000)
        result=adapter_call(chosen,prompt,keys.get(chosen))
        tokens=max(1,len(prompt.split()))
        cost=round(tokens/1000*PROVIDERS[chosen]["cost_per_1k"],6)
        entry={"tenant":tenant,"task":task,"provider":chosen,"tokens":tokens,"cost":cost,"latency_ms":PROVIDERS[chosen]["latency_ms"]}
        self.meter.append(entry); self.audit.append({"event":"route",**entry})
        return {**result,**entry}
    def usage(self,tenant):
        rows=[m for m in self.meter if m["tenant"]==tenant]
        return {"tenant":tenant,"requests":len(rows),"tokens":sum(r["tokens"] for r in rows),"cost":round(sum(r["cost"] for r in rows),6)}

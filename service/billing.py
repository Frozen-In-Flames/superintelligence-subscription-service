TIERS={"starter":{"price_monthly":49,"providers":["frozen-in-flames-llm"],"seats":5},
"agency":{"price_monthly":499,"providers":["frozen-in-flames-llm","openai","anthropic","gemini","mistral","cohere"],"seats":100},
"enterprise":{"price_monthly":2499,"providers":["frozen-in-flames-llm","openai","anthropic","gemini","mistral","cohere"],"seats":1000}}
class Subscription:
    STATES={"trialing","active","past_due","canceled"}
    def __init__(self,tenant,tier): self.tenant=tenant; self.tier=tier; self.state="trialing"
    def transition(self,event):
        table={("trialing","pay"):"active",("trialing","cancel"):"canceled",("active","payment_failed"):"past_due",
               ("past_due","pay"):"active",("active","cancel"):"canceled",("past_due","cancel"):"canceled"}
        key=(self.state,event)
        if key not in table: raise ValueError(f"invalid transition {key}")
        self.state=table[key]; return self.state
    def providers(self): return TIERS[self.tier]["providers"] if self.state in ("trialing","active") else []
    def stripe_checkout(self):
        # Test-mode integration code; live keys supplied by operator, never committed.
        return {"provider":"stripe","mode":"test","tenant":self.tenant,"tier":self.tier,
                "amount":TIERS[self.tier]["price_monthly"]*100,"currency":"usd","interval":"month"}

ROLES={"admin":{"route","manage_providers","view_usage","manage_billing"},
"operator":{"route","view_usage"},"viewer":{"view_usage"}}
class Access:
    def __init__(self): self.audit=[]
    def check(self,tenant,user_tenant,role,action):
        ok = tenant==user_tenant and action in ROLES.get(role,set())
        self.audit.append({"tenant":tenant,"role":role,"action":action,"allowed":ok})
        if not ok: raise PermissionError(f"{role} cannot {action} on {tenant}")
        return True

# helpers.py
def parse_merchant_trans_id(raw: str):
    s = str(raw)
    if ":" in s:
        kind, sid = s.split(":", 1)
        return kind, int(sid)
    return "service", int(s)

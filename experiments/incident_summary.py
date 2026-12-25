"""Template incident summary (no LLM key needed) + optional LLM hook."""
def summarize(line,op,rate,limit,top_cause):
    sev='CRITICAL' if rate>=2*limit else 'WARNING'
    return f"[{sev}] {line} {op}: reject rate {rate:.2%} vs limit {limit:.2%}. Likely cause: {top_cause}. Action: contain stock since last good window, notify line owner, start failure-tree investigation."

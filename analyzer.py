import re
import database, gemini_service, tavily_service, risk_engine
from gemini_service import ConfigError, ServiceError
MAX_LEN = 8000

def redact(t):
    return re.sub(r"\b\d{9,}\b", "[number hidden]", t)[:3000]

def analyze(kind, text, uid):
    text = (text or "").strip()
    if len(text) < 5: raise ValueError("Please enter at least a few words to analyze.")
    if len(text) > MAX_LEN: raise ValueError(f"Content is too long (max {MAX_LEN} characters).")
    gemini_service.require_key(); tavily_service.require_key()
    urls = risk_engine.extract_urls(text)
    hosts = list(dict.fromkeys(h for h in map(risk_engine.host_of, urls) if h))[:2]
    queries = [f"{h} scam fraud reviews" for h in hosts] or [f"scam check: {redact(text)[:120]}"]
    findings, werr = tavily_service.verify(queries)
    evidence = "\n".join(f"- {f['title']} ({f['url']}): {f['snippet']}" for f in findings)
    ai = gemini_service.analyze(kind, text, evidence)
    h, signs = risk_engine.heuristic(text)
    score = risk_engine.combine(ai["risk_score"], h)
    result = {"risk_score": score, "risk_level": risk_engine.level(score), "category": ai["category"],
              "warning_signs": ai["warning_signs"], "rule_based_signs": signs, "explanation": ai["explanation"],
              "recommended_actions": ai["recommended_actions"], "claims_to_verify": ai["claims_to_verify"],
              "verification": {"queries": queries, "findings": findings, "error": werr}}
    result["id"] = database.save_analysis(uid, kind, redact(text), result)
    return result

import re
from urllib.parse import urlparse
KW = {"otp":18,"one time password":18,"cvv":20,"upi pin":22,"pin":6,"urgent":10,"immediately":8,"act now":10,"verify your account":15,"account suspended":15,"account blocked":15,"kyc":12,"lottery":18,"you have won":18,"prize":12,"claim":6,"gift card":15,"processing fee":15,"registration fee":15,"refund":8,"click the link":12,"click here":10,"work from home":10,"remote access":15,"anydesk":20,"teamviewer":20,"bitcoin":10,"crypto":8,"final notice":10,"limited time":8,"customs":8}
SHORT = {"bit.ly","tinyurl.com","t.co","goo.gl","is.gd","cutt.ly","rb.gy","shorturl.at"}
BAD_TLD = {"xyz","top","click","link","live","online","shop","icu","club","buzz","work","support","rest"}
BRANDS = ["paypal","amazon","google","microsoft","apple","netflix","sbi","hdfc","icici","paytm","phonepe","flipkart"]
URL_RE = re.compile(r"(?:https?://|www\.)[^\s<>\"']+|\b(?:[a-z0-9-]+\.)+(?:com|net|org|in|xyz|top|info|co|io|link|click|live|shop|online|icu|club|app|site|support)\b(?:/[^\s<>\"']*)?", re.I)

def extract_urls(text):
    seen, out = set(), []
    for m in URL_RE.findall(text):
        m = m.rstrip(".,);]")
        if m.lower() not in seen:
            seen.add(m.lower()); out.append(m)
    return out[:10]

def host_of(url):
    try:
        return (urlparse(url if "://" in url else "http://" + url).hostname or "").lower()
    except ValueError:
        return ""

def url_flags(url):
    f, host = [], host_of(url)
    if not host: return ["Link could not be parsed"]
    if re.fullmatch(r"[\d.]+", host): f.append("Uses a raw IP address instead of a domain name")
    if "xn--" in host: f.append("Uses look-alike (punycode) characters")
    if host in SHORT: f.append("Shortened link hides the real destination")
    if host.rsplit(".", 1)[-1] in BAD_TLD: f.append("Uses a domain ending often abused by scammers")
    if "@" in url: f.append("Contains '@' which can disguise the real address")
    if host.count(".") >= 4: f.append("Has an unusually long chain of subdomains")
    if host.count("-") >= 3: f.append("Has many hyphens, common in fake domains")
    if url.lower().startswith("http://"): f.append("Does not use encrypted HTTPS")
    for b in BRANDS:
        if b in host and not re.search(rf"(^|\.){b}\.(com|in|co\.in)$", host):
            f.append(f"Mentions '{b}' but is not the official {b} domain"); break
    return f

def heuristic(text):
    low, score, signs = text.lower(), 0, []
    for k, w in KW.items():
        if re.search(rf"\b{re.escape(k)}\b", low): score += w; signs.append(f"Contains pressure/scam phrase: '{k}'")
    for u in extract_urls(text):
        fl = url_flags(u); score += 15 * len(fl)
        signs += [f"{host_of(u) or u}: {x}" for x in fl]
    return min(score, 100), signs

def combine(ai, h):
    s = round(0.7 * ai + 0.3 * h)
    if h >= 60: s = max(s, 60)
    return max(0, min(100, s))

def level(score):
    return "Low" if score < 35 else "Medium" if score < 65 else "High"

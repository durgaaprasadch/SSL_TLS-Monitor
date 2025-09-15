import socket, ssl
from datetime import datetime, timezone
import requests

def get_certificate_info(domain):
    context = ssl.create_default_context()
    try:
        with socket.create_connection((domain, 443), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=domain) as ssock:
                cert = ssock.getpeercert()
                tls_version = ssock.version()
    except Exception as e:
        return {"domain": domain, "error": str(e)}

    issuer = dict(x[0] for x in cert['issuer']).get('organizationName', 'Unknown')
    subject = dict(x[0] for x in cert['subject']).get('commonName', 'Unknown')
    expiry = datetime.strptime(cert['notAfter'], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
    days_left = (expiry - datetime.now(timezone.utc)).days

    return {
        "domain": domain,
        "issuer": issuer,
        "subject": subject,
        "expiry_date": expiry,
        "days_left": days_left,
        "tls_version": tls_version
    }

def analyze_certificate(info):
    issues = []
    if "error" in info:
        issues.append("Certificate error")
    elif info["days_left"] < 0:
        issues.append("❌ Certificate expired")
    elif info["days_left"] < 30:
        issues.append("⚠️ Certificate expiring soon")
    else:
        issues.append("✅ Certificate valid")

    if info.get("tls_version") in ["TLSv1", "TLSv1.1"]:
        issues.append(f"⚠️ Insecure TLS ({info['tls_version']})")
    else:
        issues.append(f"TLS OK ({info.get('tls_version')})")

    return issues

def check_https_redirect(domain):
    try:
        r = requests.get(f"http://{domain}", timeout=5, allow_redirects=True)
        return r.url.startswith("https://")
    except:
        return False

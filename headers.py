import requests

def check_security_headers(domain):
    headers_result = {
        "hsts": False,
        "x_frame": False,
        "csp": False,
        "x_content_type": False
    }

    try:
        r = requests.get(f"https://{domain}", timeout=5)
        headers = {k.lower(): v for k, v in r.headers.items()}

        headers_result["hsts"] = "strict-transport-security" in headers
        headers_result["x_frame"] = "x-frame-options" in headers
        headers_result["csp"] = "content-security-policy" in headers
        headers_result["x_content_type"] = "x-content-type-options" in headers

    except Exception as e:
        headers_result["error"] = str(e)

    return headers_result

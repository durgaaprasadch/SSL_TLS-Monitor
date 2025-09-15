import argparse
from datetime import datetime, timezone
from scanner import get_certificate_info, analyze_certificate, check_https_redirect
from headers import check_security_headers
from database import init_db, save_scan, get_latest_scans

def run_scan(domain):
    try:
        cert_info = get_certificate_info(domain)
        issues = analyze_certificate(cert_info)
        headers = check_security_headers(domain)
        https_redirect = check_https_redirect(domain)
        scanned_at = datetime.now(timezone.utc).isoformat()

        save_scan(
            cert_info["domain"],
            cert_info["issuer"],
            cert_info["expiry_date"],
            cert_info["days_left"],
            issues,
            headers,
            cert_info.get("tls_version", "Unknown"),
            https_redirect,
            scanned_at
        )

        print(f"\n✅ Scan complete for {domain}")
        print(f"🌍 Domain: {cert_info['domain']}")
        print(f"🔐 Issuer: {cert_info['issuer']}")
        print(f"📅 Expiry: {cert_info['expiry_date']} ({cert_info['days_left']} days left)")
        print(f"⚠️ Issues: {issues}")
        print(f"🛡 Headers: {headers}")
        print(f"🌐 HTTPS Redirect: {'Yes' if https_redirect else 'No'}")
        print(f"TLS Version: {cert_info.get('tls_version', 'Unknown')}")
        print("-" * 50)

    except Exception as e:
        print(f"❌ Error scanning {domain}: {e}")

def show_history():
    scans = get_latest_scans()
    if not scans:
        print("No scan history found.")
        return

    print("\n📜 Scan History:")
    for scan in scans:
        print(f"🌍 {scan['domain']} | Issuer: {scan['issuer']} | Expiry: {scan['expiry_date']} | Days left: {scan['days_left']}")
        print(f"   Issues: {scan['issues']}")
        print(f"   Headers: HSTS: {scan['hsts']} | X-Frame: {scan['x_frame']} | CSP: {scan['csp']} | X-Content-Type: {scan['x_content_type']}")
        print(f"   TLS: {scan['tls_version']} | HTTPS Redirect: {scan['https_redirect']}")
        print("-" * 50)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="SSL/TLS Security Monitor CLI Tool")
    parser.add_argument("-d", "--domain", help="Domain to scan (e.g., google.com)")
    parser.add_argument("-H", "--history", action="store_true", help="Show scan history")

    args = parser.parse_args()
    init_db()

    if args.domain:
        run_scan(args.domain)
    elif args.history:
        show_history()
    else:
        parser.print_help()

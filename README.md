# SSL_TLS-Monitor
A Python-based Command Line Tool to monitor SSL/TLS certificates, check HTTPS security, and detect misconfigurations. It helps security teams and developers ensure domains are secure and certificates are valid.

🔒 **SSL/TLS Monitor (CLI Tool)**


A Python-based Command-Line Tool to monitor SSL/TLS certificates, check HTTPS security, and detect misconfigurations.
This tool helps security teams, DevOps engineers, and developers ensure their domains are properly secured and certificates don’t expire unnoticed.

🚀 **Features**

✅ SSL/TLS Certificate Info → issuer, expiry date, days left

✅ Detect expired or soon-to-expire certificates

✅ Identify insecure TLS versions (TLS 1.0, TLS 1.1)

✅ Verify if domain redirects HTTP → HTTPS

✅ Check critical HTTP Security Headers:

      Strict-Transport-Security (HSTS)

      X-Frame-Options

      Content-Security-Policy (CSP)

      X-Content-Type-Options

✅ Save all scan results into SQLite database

✅ View historical scans directly from CLI

✅ Lightweight, portable, and works on Windows, Linux, macOS

--------------------------------------------------------------------------------------------------------------------------------------------------------------------

📂 **Project Structure**
SSL-TLS-Monitor/
│ 

├─ cli.py            # Main CLI tool (entrypoint) 

├─ scanner.py        # SSL/TLS certificate functions

├─ headers.py        # Security headers checker

├─ database.py       # SQLite database manager

├─ requirements.txt  # Dependencies

├─ .gitignore        # Ignore cache/db files

└─ README.md         # Documentation
--------------------------------------------------------------------------------------------------------------------------------------------------------------------
📦 **Installation**

1. Clone the repository:

       git clone https://github.com/durgaaprasadch/SSL_TLS-Monitor.git
   

2. Change Directory
  
       cd SSL-TLS-Monitor

3. Install dependencies

       pip install -r requirements.txt


Dependencies:


requests → HTTP requests

tabulate → Table formatting in CLI (optional, if added later)

colorama → Colored terminal output (optional)


--------------------------------------------------------------------------------------------------------------------------------------------------------------------
🛠 **Usage**
🔍 Scan a single domain

     python cli.py -d google.com

📜 View scan history

     python cli.py -H

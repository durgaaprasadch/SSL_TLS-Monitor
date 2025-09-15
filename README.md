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


└─ README.md         # Documentation
--------------------------------------------------------------------------------------------------------------------------------------------------------------------
📦 **Installation**

1. Clone the repository:

   



       git clone https://github.com/durgaaprasadch/SSL_TLS-Monitor.git
   <img width="1090" height="195" alt="Screenshot 2025-09-16 000106" src="https://github.com/user-attachments/assets/1f2f7f0e-47ee-476f-baab-d97b64837620" />
   

3. Change Directory
  
       cd SSL-TLS-Monitor

4. Install dependencies
  



       pip install -r requirements.txt
   <img width="1919" height="461" alt="Screenshot 2025-09-16 000219" src="https://github.com/user-attachments/assets/80151be9-1c4e-4110-83d9-e7e1b688ac6c" />






--------------------------------------------------------------------------------------------------------------------------------------------------------------------
🛠 **Usage**
🔍  Scan a single domain:
     python cli.py -d google.com

<img width="1162" height="533" alt="Screenshot 2025-09-16 000352" src="https://github.com/user-attachments/assets/e6d15fa5-8679-4683-a46c-e661c3ff2afd" />





📜 View scan history:

     python cli.py -H

<img width="1255" height="437" alt="Screenshot 2025-09-16 001549" src="https://github.com/user-attachments/assets/099990eb-c14a-49e9-bca1-0879e6b84516" />



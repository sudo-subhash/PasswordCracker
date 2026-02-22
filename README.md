# PasswordCracker
This PasswordCracker simple command line  tool is desined to crack hashes and alos generate hashes from password.This simple  tool is very easy to use .


📋 Usage Examples
1. Basic Usage (your requested format)
bash

python3 passwordcracker.py -H 5f4dcc3b5aa765d61d8327deb882cf99 -w wordlist.txt -a md5

2. With SHA-256
bash

python3 passwordcracker.py -H 5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8 -w wordlist.txt -a sha256

3. Verbose Mode (shows detailed progress)
bash

python3 passwordcracker.py -H 5f4dcc3b5aa765d61d8327deb882cf99 -w wordlist.txt -a md5 -v

4. Generate a Hash
bash

python3 passwordcracker.py --generate --password "mypassword" -a sha256

5. Create a Test Wordlist
bash

python3 passwordcracker.py --create-wordlist mywordlist.txt

6. With MySQL Hash
bash

python3 passwordcracker.py -H "*2470C0C06DEE42FD1618BB99005ADCA2EC9D1E19" -w wordlist.txt -a mysql41

7. Quiet Mode (minimal output)
bash

python3 passwordcracker.py -H 5f4dcc3b5aa765d61d8327deb882cf99 -w wordlist.txt -a md5 --quiet

🎯 Command Line Arguments
Argument	Description	Example
-H / --hash	Target hash to crack	-H 5f4dcc3b5aa765d61d8327deb882cf99
-w / --wordlist	Path to wordlist file	-w rockyou.txt
-a / --algorithm	Hash algorithm (md5, sha1, sha256, etc.)	-a sha256
-v / --verbose	Show detailed progress	-v
--generate	Generate hash from password	--generate
--password	Password for hash generation	--password "hello"
--create-wordlist	Create test wordlist	--create-wordlist test.txt
--quiet	Suppress banner, show only results	--quiet
🔧 Supported Algorithms

The tool now supports:

    md5 - 32 character hex hash

    sha1 - 40 character hex hash

    sha224 - 56 character hex hash

    sha256 - 64 character hex hash

    sha384 - 96 character hex hash

    sha512 - 128 character hex hash

    mysql41 - MySQL 4.1+ PASSWORD() format (starts with *)

    ntlm - Windows NTLM hash (32 character hex)

📊 Sample Output
bash

$ python3 passwordcracker.py -H 5f4dcc3b5aa765d61d8327deb882cf99 -w test.txt -a md5

⚠️  WARNING: This tool is for educational purposes only!
   Use only on systems you own or have explicit permission to test!

======================================================================
🔐 PASSWORD CRACKER TOOL (Educational Purpose Only)
======================================================================
Target Hash: 5f4dcc3b5aa765d61d8327deb882cf99
Wordlist:    test.txt
Algorithm:   MD5
======================================================================
[*] Wordlist size: 1.2 KB
[*] Total passwords to try: 40
[*] Starting crack... (Ctrl+C to stop)


======================================================================
✅ SUCCESS! Password Found!
======================================================================
🔓 Password: password
📊 Attempts: 1
⏱️  Time: 0.0 seconds
⚡ Speed: 148.52 attempts/second
======================================================================

🚀 Quick Start Guide

    Make the script executable:

bash

chmod +x passwordcracker.py

    Create a test wordlist:

bash

python3 passwordcracker.py --create-wordlist test.txt

    Generate a test hash:

bash

python3 passwordcracker.py --generate --password "password" -a md5

    Crack the hash:

bash

python3 passwordcracker.py -H 5f4dcc3b5aa765d61d8327deb882cf99 -w test.txt -a md5

💡 Pro Tips

    For large wordlists, use quiet mode for faster execution:

bash

python3 passwordcracker.py -H <hash> -w large.txt -a md5 --quiet

    Chain commands to generate and crack:

bash

HASH=$(python3 passwordcracker.py --generate --password "test123" -a sha256 | grep "Generated Hash" | cut -d' ' -f4)
python3 passwordcracker.py -H $HASH -w wordlist.txt -a sha256

    Use with common wordlists like rockyou.txt:

bash

# Download rockyou.txt if you don't have it
wget https://github.com/brannondorsey/naive-hashcat/releases/download/data/rockyou.txt
python3 passwordcracker.py -H <hash> -w rockyou.txt -a md5

This command-line version is perfect for scripting, automation, and integration with other security tools while maintaining the exact format you requested!

#!/usr/bin/env python3
"""
Password Cracking Tool - Command Line Version
Usage: python3 passwordcracker.py -H <hash> -w <wordlist> -a <algorithm>
For authorized security testing and learning only!
"""

import hashlib
import argparse
import time
import os
import sys
from datetime import datetime

class PasswordCracker:
    def __init__(self):
        self.attempts = 0
        self.start_time = None
        self.end_time = None
        self.found_password = None
        
    def calculate_hash(self, password, algorithm='md5'):
        """Calculate hash of a password using specified algorithm"""
        password_bytes = password.encode('utf-8')
        
        # Handle different hash algorithms
        algorithm = algorithm.lower()
        
        try:
            if algorithm == 'md5':
                return hashlib.md5(password_bytes).hexdigest()
            elif algorithm == 'sha1':
                return hashlib.sha1(password_bytes).hexdigest()
            elif algorithm == 'sha224':
                return hashlib.sha224(password_bytes).hexdigest()
            elif algorithm == 'sha256':
                return hashlib.sha256(password_bytes).hexdigest()
            elif algorithm == 'sha384':
                return hashlib.sha384(password_bytes).hexdigest()
            elif algorithm == 'sha512':
                return hashlib.sha512(password_bytes).hexdigest()
            elif algorithm == 'mysql41':
                # MySQL 4.1+ hashing (PASSWORD() function)
                return '*' + hashlib.sha1(hashlib.sha1(password_bytes).digest()).hexdigest().upper()
            elif algorithm == 'ntlm':
                # NTLM hash requires md4 which may not be available in all hashlib
                try:
                    import binascii
                    # Create MD4 hash (not always available in hashlib)
                    if 'md4' in hashlib.algorithms_available:
                        hash_obj = hashlib.new('md4', password.encode('utf-16le'))
                        return hash_obj.hexdigest()
                    else:
                        # Fallback message
                        print("[!] MD4 not available in this Python installation")
                        return None
                except:
                    print("[!] NTLM hashing error")
                    return None
            else:
                raise ValueError(f"Unsupported algorithm: {algorithm}")
        except Exception as e:
            # Silently fail for hash calculation errors
            return None
    
    def dictionary_attack(self, target_hash, wordlist_path, algorithm='md5', verbose=False):
        """
        Perform dictionary attack using a wordlist
        """
        # Print banner
        if not verbose:
            self._print_banner(target_hash, wordlist_path, algorithm)
        
        # Check if wordlist exists
        if not os.path.exists(wordlist_path):
            print(f"[-] Error: Wordlist file '{wordlist_path}' not found!")
            return False
        
        # Get file size
        file_size = os.path.getsize(wordlist_path)
        print(f"[*] Wordlist size: {self._format_file_size(file_size)}")
        
        self.start_time = time.time()
        self.attempts = 0
        last_progress_time = time.time()
        progress_interval = 1  # Update progress every second
        
        try:
            # First, let's count total lines for accurate progress
            print("[*] Counting lines in wordlist...")
            with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
                total_lines = sum(1 for _ in f)
            
            print(f"[*] Total passwords to try: {total_lines:,}")
            print("[*] Starting crack... (Ctrl+C to stop)\n")
            
            # Perform attack
            with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as wordlist:
                for word in wordlist:
                    word = word.rstrip('\n\r')  # More efficient than strip()
                    self.attempts += 1
                    
                    # Calculate hash - FIXED: Now using hashlib correctly
                    try:
                        if algorithm == 'md5':
                            word_hash = hashlib.md5(word.encode('utf-8')).hexdigest()
                        elif algorithm == 'sha1':
                            word_hash = hashlib.sha1(word.encode('utf-8')).hexdigest()
                        elif algorithm == 'sha256':
                            word_hash = hashlib.sha256(word.encode('utf-8')).hexdigest()
                        elif algorithm == 'sha224':
                            word_hash = hashlib.sha224(word.encode('utf-8')).hexdigest()
                        elif algorithm == 'sha384':
                            word_hash = hashlib.sha384(word.encode('utf-8')).hexdigest()
                        elif algorithm == 'sha512':
                            word_hash = hashlib.sha512(word.encode('utf-8')).hexdigest()
                        elif algorithm == 'mysql41':
                            # MySQL 4.1+ hashing
                            word_hash = '*' + hashlib.sha1(hashlib.sha1(word.encode('utf-8')).digest()).hexdigest().upper()
                        else:
                            word_hash = None
                    except:
                        continue  # Skip if hash calculation fails
                    
                    # Show progress
                    current_time = time.time()
                    if verbose and current_time - last_progress_time >= progress_interval:
                        self._print_progress(total_lines)
                        last_progress_time = current_time
                    elif not verbose and self.attempts % 100000 == 0:
                        elapsed = time.time() - self.start_time
                        speed = self.attempts / elapsed if elapsed > 0 else 0
                        progress = (self.attempts / total_lines) * 100
                        print(f"[*] Progress: {progress:.2f}% | "
                              f"Attempts: {self.attempts:,} | "
                              f"Speed: {speed:.0f} pwd/sec")
                    
                    # Check for match
                    if word_hash and word_hash == target_hash:
                        self.end_time = time.time()
                        self.found_password = word
                        self._print_success()
                        return True
                        
        except KeyboardInterrupt:
            print("\n\n[!] Attack interrupted by user")
            self.end_time = time.time()
            self._print_stats()
            return False
        except Exception as e:
            print(f"\n[-] Error during attack: {e}")
            import traceback
            traceback.print_exc()
            return False
        
        self.end_time = time.time()
        print("\n[-] Password not found in dictionary")
        self._print_stats()
        return False
    
    def _print_banner(self, target_hash, wordlist_path, algorithm):
        """Print attack banner"""
        print("\n" + "="*70)
        print("🔐 PASSWORD CRACKER TOOL (Educational Purpose Only)")
        print("="*70)
        print(f"Target Hash: {target_hash}")
        print(f"Wordlist:    {wordlist_path}")
        print(f"Algorithm:   {algorithm.upper()}")
        print("="*70)
    
    def _print_progress(self, total_lines):
        """Print progress update"""
        elapsed = time.time() - self.start_time
        speed = self.attempts / elapsed if elapsed > 0 else 0
        progress = (self.attempts / total_lines) * 100
        
        # Estimate time remaining
        if speed > 0:
            remaining_attempts = total_lines - self.attempts
            eta_seconds = remaining_attempts / speed
            eta = self._format_time(eta_seconds)
        else:
            eta = "Unknown"
        
        print(f"\r[*] Progress: {progress:.2f}% | "
              f"Attempts: {self.attempts:,} | "
              f"Speed: {speed:.0f} pwd/sec | "
              f"ETA: {eta}", end='', flush=True)
    
    def _print_success(self):
        """Print success message and statistics"""
        duration = self.end_time - self.start_time
        print("\n\n" + "="*70)
        print("✅ SUCCESS! Password Found!")
        print("="*70)
        print(f"🔓 Password: {self.found_password}")
        print(f"📊 Attempts: {self.attempts:,}")
        print(f"⏱️  Time: {self._format_time(duration)}")
        print(f"⚡ Speed: {self.attempts/duration:.2f} attempts/second")
        print("="*70 + "\n")
    
    def _print_stats(self):
        """Print failure statistics"""
        duration = self.end_time - self.start_time
        print("\n" + "="*70)
        print("📊 Attack Statistics")
        print("="*70)
        print(f"📊 Total attempts: {self.attempts:,}")
        print(f"⏱️  Time elapsed: {self._format_time(duration)}")
        if duration > 0:
            print(f"⚡ Average speed: {self.attempts/duration:.2f} attempts/second")
        print("="*70 + "\n")
    
    @staticmethod
    def _format_file_size(size_bytes):
        """Format file size in human-readable format"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} TB"
    
    @staticmethod
    def _format_time(seconds):
        """Format time in human-readable format"""
        if seconds < 60:
            return f"{seconds:.1f} seconds"
        elif seconds < 3600:
            minutes = seconds / 60
            return f"{minutes:.1f} minutes"
        elif seconds < 86400:
            hours = seconds / 3600
            return f"{hours:.1f} hours"
        else:
            days = seconds / 86400
            return f"{days:.1f} days"


def create_test_wordlist(filename='test_wordlist.txt'):
    """Create a simple test wordlist"""
    common_passwords = [
        'password', '123456', '12345678', '1234', 'qwerty', 'abc123',
        'monkey', 'letmein', 'dragon', 'baseball', 'iloveyou', 'trustno1',
        'sunshine', 'master', 'welcome', 'shadow', 'ashley', 'football',
        'jesus', 'michael', 'ninja', 'mustang', 'password1', 'admin',
        'hello', 'secret', 'admin123', 'root', 'toor', 'qwerty123',
        '1q2w3e4r', '12345', 'password123', 'princess', 'rockyou',
        'computer', 'internet', 'security', 'hacker', 'login'
    ]
    
    with open(filename, 'w') as f:
        for pwd in common_passwords:
            f.write(pwd + '\n')
    
    print(f"[+] Created test wordlist: {filename}")
    print(f"[+] Contains {len(common_passwords)} common passwords")
    return filename


def main():
    """Main function with argument parsing"""
    parser = argparse.ArgumentParser(
        description='Password Cracking Tool - Educational Purpose Only',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python3 passwordcracker.py -H 5f4dcc3b5aa765d61d8327deb882cf99 -w wordlist.txt -a md5
  python3 passwordcracker.py -H 5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8 -w rockyou.txt -a sha1
  python3 passwordcracker.py -H 5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8 -w wordlist.txt -a sha256 -v
  python3 passwordcracker.py --generate --password "mypassword" -a sha256
        '''
    )
    
    # Main arguments
    parser.add_argument('-H', '--hash', help='Target hash to crack')
    parser.add_argument('-w', '--wordlist', help='Path to wordlist file')
    parser.add_argument('-a', '--algorithm', default='md5', 
                       choices=['md5', 'sha1', 'sha224', 'sha256', 'sha384', 'sha512', 'mysql41', 'ntlm'],
                       help='Hash algorithm (default: md5)')
    
    # Additional options
    parser.add_argument('-v', '--verbose', action='store_true', 
                       help='Show detailed progress')
    parser.add_argument('--generate', action='store_true',
                       help='Generate hash from a password')
    parser.add_argument('--password', help='Password to generate hash (with --generate)')
    parser.add_argument('--create-wordlist', metavar='FILENAME',
                       help='Create a test wordlist with common passwords')
    parser.add_argument('--quiet', action='store_true',
                       help='Suppress banner and show only results')
    
    args = parser.parse_args()
    
    # Show warning
    if not args.quiet:
        print("\n⚠️  WARNING: This tool is for educational purposes only!")
        print("   Use only on systems you own or have explicit permission to test!\n")
    
    # Handle wordlist creation
    if args.create_wordlist:
        create_test_wordlist(args.create_wordlist)
        return
    
    # Handle hash generation
    if args.generate:
        if not args.password:
            print("[-] Error: --password required with --generate")
            return
        
        cracker = PasswordCracker()
        # Direct hashlib call for generation
        password_bytes = args.password.encode('utf-8')
        if args.algorithm == 'md5':
            hash_value = hashlib.md5(password_bytes).hexdigest()
        elif args.algorithm == 'sha1':
            hash_value = hashlib.sha1(password_bytes).hexdigest()
        elif args.algorithm == 'sha256':
            hash_value = hashlib.sha256(password_bytes).hexdigest()
        elif args.algorithm == 'sha224':
            hash_value = hashlib.sha224(password_bytes).hexdigest()
        elif args.algorithm == 'sha384':
            hash_value = hashlib.sha384(password_bytes).hexdigest()
        elif args.algorithm == 'sha512':
            hash_value = hashlib.sha512(password_bytes).hexdigest()
        elif args.algorithm == 'mysql41':
            hash_value = '*' + hashlib.sha1(hashlib.sha1(password_bytes).digest()).hexdigest().upper()
        else:
            hash_value = None
            
        if hash_value:
            print(f"\n[+] Password: {args.password}")
            print(f"[+] Algorithm: {args.algorithm}")
            print(f"[+] Generated Hash: {hash_value}")
        return
    
    # Validate required arguments for cracking
    if not args.hash:
        print("[-] Error: Target hash (-H) is required for cracking")
        parser.print_help()
        return
    
    if not args.wordlist:
        print("[-] Error: Wordlist file (-w) is required for cracking")
        print("\nTip: Use --create-wordlist to create a test wordlist")
        return
    
    # Perform dictionary attack
    cracker = PasswordCracker()
    cracker.dictionary_attack(args.hash, args.wordlist, args.algorithm, args.verbose)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!] Interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n[-] Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
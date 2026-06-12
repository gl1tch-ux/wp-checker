import requests
from concurrent.futures import ThreadPoolExecutor
import argparse
import sys

OUTPUT_FILE = "wp_sites.txt"   
TIMEOUT = 5                  
THREADS = 10                   

def check_wordpress(url):
    """
    Checks if a specific URL is running WordPress.
    """
    url = url.strip()

    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=TIMEOUT, allow_redirects=True)
        
        if response.status_code == 200:
            content = response.text
            
            if 'wp-content' in content or 'wp-includes' in content:
                return url
            
    except requests.RequestException:
        pass
    
    return None

def main():
    parser = argparse.ArgumentParser(description="Check a list of URLs for WordPress.")
    parser.add_argument("file_path", help="Path to the text file containing URLs")
    
    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(1)
        
    args = parser.parse_args()
    input_file = args.file_path

    print(f"[*] Reading URLs from: {input_file}")
    
    try:
        with open(input_file, 'r') as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"[!] Error: Could not find file '{input_file}'. Please check the path.")
        return
    except Exception as e:
        print(f"[!] Error reading file: {e}")
        return

    if not urls:
        print("[!] The file is empty.")
        return

    print(f"[*] Starting scan on {len(urls)} URLs...")
    
    found_wp_sites = []

    with ThreadPoolExecutor(max_workers=THREADS) as executor:
        results = executor.map(check_wordpress, urls)

        for result in results:
            if result:
                found_wp_sites.append(result)
                print(f"[+] WordPress Found: {result}")

    if found_wp_sites:
        with open(OUTPUT_FILE, 'w') as f:
            for site in found_wp_sites:
                f.write(site + '\n')
        print(f"\n[*] Done. Saved {len(found_wp_sites)} WordPress sites to {OUTPUT_FILE}")
    else:
        print("\n[*] Scan complete. No WordPress sites found.")

if __name__ == "__main__":
    main()

# WordPress Site Detector

A fast, multi-threaded Python script that scans a list of URLs and identifies which ones are running WordPress.

## Features

- Multi-threaded scanning for fast results
- Detects WordPress via page content fingerprinting (`wp-content`, `wp-includes`)
- Saves all discovered WordPress sites to an output file
- Handles redirects and connection errors gracefully
- Configurable timeout, thread count, and output file

## Requirements

- Python 3.x
- `requests` library

Install dependencies:

```bash
pip install requests
```

## Usage

```bash
python3 wp_detector.py <path_to_url_list>
```

### Example

```bash
python3 wp_detector.py urls.txt
```

The input file should contain one URL per line:

```
https://example.com
https://another-site.org
https://myblog.net
```

## Output

- Matching WordPress sites are printed to the console in real time.
- All results are saved to `wp_sites.txt` in the working directory.

## Configuration

You can adjust these constants at the top of the script:

| Constant      | Default        | Description                              |
|---------------|----------------|------------------------------------------|
| `OUTPUT_FILE` | `wp_sites.txt` | File to save discovered WordPress sites  |
| `TIMEOUT`     | `5`            | HTTP request timeout in seconds          |
| `THREADS`     | `10`           | Number of concurrent threads             |

## How It Works

1. Reads URLs from the provided text file.
2. Sends an HTTP GET request to each URL using a browser-like User-Agent.
3. Checks the response body for WordPress-specific strings (`wp-content`, `wp-includes`).
4. Logs and saves any URL where WordPress is detected.

## Notes

- Only URLs returning HTTP `200` are checked for WordPress fingerprints.
- Redirects are followed automatically.
- Connection errors and timeouts are silently skipped.
- Ensure you have permission to scan any URLs you provide.

## Author

Developed by G1ITCH01

import requests
from bs4 import BeautifulSoup


def scrape_titles(url: str) -> list[str]:
    if not url or not url.strip():
        raise ValueError("URL cannot be empty.")

    if not url.startswith("http://") and not url.startswith("https://"):
        raise ValueError("Invalid URL. Must start with http:// or https://")

    try:
        response = requests.get(url.strip(), timeout=10)
        response.raise_for_status()
    except requests.exceptions.MissingSchema:
        raise ValueError("Invalid URL format.")
    except requests.exceptions.ConnectionError:
        raise ConnectionError("Failed to connect. Check the URL or your internet connection.")
    except requests.exceptions.Timeout:
        raise TimeoutError("Request timed out. The site took too long to respond.")
    except requests.exceptions.HTTPError as e:
        raise RuntimeError(f"HTTP error: {e}")
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Request failed: {e}")

    soup = BeautifulSoup(response.text, "html.parser")
    headings = [tag.get_text(strip=True) for tag in soup.find_all("h2") if tag.get_text(strip=True)]

    if not headings:
        raise LookupError("No <h2> tags found on this page.")

    return headings

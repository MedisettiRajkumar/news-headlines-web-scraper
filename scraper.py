import requests
from bs4 import BeautifulSoup

# URL of the news site (You can choose others like 'https://www.bbc.com' or 'https://www.hindustantimes.com')
url = 'https://www.thehindu.com/'

# Set headers to avoid request blocking
headers = {
    'User-Agent': 'Mozilla/5.0'
}

try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()  # Raises HTTPError if status is 4xx or 5xx
    soup = BeautifulSoup(response.text, 'html.parser')

    # Fetch all h3 tags (change to h2 or title if needed depending on the site)
    headlines = soup.find_all(['h2', 'h3'])

    # Extract text and filter empty results
    titles = [headline.text.strip() for headline in headlines if headline.text.strip() != ""]

    # Save to .txt file
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for i, title in enumerate(titles, 1):
            file.write(f"{i}. {title}\n")

    print(f"✅ {len(titles)} headlines saved to 'headlines.txt'")

except requests.exceptions.RequestException as e:
    print("❌ Error fetching the URL:", e)
except Exception as e:
    print("❌ An unexpected error occurred:", e)

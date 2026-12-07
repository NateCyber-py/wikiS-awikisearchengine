import webbrowser
import sys
import requests

API_URL = "https://en.wikipedia.org/w/api.php"

HEADERS = {
    "User-Agent": "WikiS-CLI/0.1.0"
}


def search_wiki(query):
    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "format": "json",
        "srlimit": 5
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            headers=HEADERS,
            timeout=10
        )

        response.raise_for_status()

        results = response.json().get("query", {}).get("search", [])

        if not results:
            print(f"No results found for '{query}'.")
            return

        print(f"\nTop results for '{query}':\n")

        for i, item in enumerate(results, start=1):
            print(f"{i}. {item['title']}")

        choice = input(
            "\nEnter a number to open and read (or press Enter to exit): "
        ).strip()

        if not choice:
            return

        if not choice.isdigit():
            print("Invalid choice.")
            return

        choice_num = int(choice)

        if choice_num < 1 or choice_num > len(results):
            print("Choice out of range.")
            return

        title = results[choice_num - 1]["title"]

        url = f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}"
        webbrowser.open_new_tab(url)

        extract_params = {
            "action": "query",
            "prop": "extracts",
            "explaintext": True,
            "titles": title,
            "format": "json"
        }

        page_response = requests.get(
            API_URL,
            params=extract_params,
            headers=HEADERS,
            timeout=10
        )

        page_response.raise_for_status()

        page_data = page_response.json()
        pages = page_data.get("query", {}).get("pages", {})
        page = next(iter(pages.values()))

        print("\n" + "=" * 60)
        print(title.upper())
        print("=" * 60 + "\n")

        print(page.get("extract", "No text found."))

    except requests.exceptions.RequestException as err:
        print(f"Request failed: {err}")


def main():
    if len(sys.argv) < 2:
        print('Usage: wikis "search term"')
        return

    query = " ".join(sys.argv[1:])
    search_wiki(query)


if __name__ == "__main__":
    main()
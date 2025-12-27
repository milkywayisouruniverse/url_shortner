import string
import random

class URLShortener:
    def __init__(self):
        self.short_to_long = {}
        self.long_to_short = {}
        self.base_url = "http://bit.ly/"

    def _generate_short_code(self, length=6):
        characters = string.ascii_letters + string.digits
        return ''.join(random.choice(characters) for _ in range(length))

    def shorten_url(self, long_url):
        # If already shortened
        if long_url in self.long_to_short:
            return self.base_url + self.long_to_short[long_url]

        short_code = self._generate_short_code()

        # Ensure uniqueness
        while short_code in self.short_to_long:
            short_code = self._generate_short_code()

        self.short_to_long[short_code] = long_url
        self.long_to_short[long_url] = short_code

        return self.base_url + short_code

    def expand_url(self, short_url):
        short_code = short_url.replace(self.base_url, "")
        return self.short_to_long.get(short_code, "URL not found")



# Driver Code (Test It)
if __name__ == "__main__":
    shortener = URLShortener()

    long_url = "https://www.google.com/search?q=cats"
    short_url = shortener.shorten_url(long_url)

    print("Short URL:", short_url)
    print("Original URL:", shortener.expand_url(short_url))

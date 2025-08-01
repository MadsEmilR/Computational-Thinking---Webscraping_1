import requests # Import Requests library to send http requests
import bs4 # Import BeautifulSoup4 library to parse HTML data

url = 'https://finance.yahoo.com/quote/UBER?p=UBER&.tsrc=fin-srch' # Define URL to scrape

userAgent = { # Define the user agent telling the Website we are using Google Chrome to avoid getting blocked
    'User-Agent':
    'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Googlebot/2.1; +http://www.google.com/bot.html) Chrome/W.X.Y.Z Safari/537.36'
}

r = requests.get(url, headers=userAgent) # Send the request including the header
htmlText = r.text # Extract the raw HTML
htmlDocument = bs4.BeautifulSoup(htmlText, 'html.parser') # Parse the raw HTML to Python

paragraphs = htmlDocument.find_all('fin-streamer') # Find all HTML elements of the type fin-streamer and store them as list

for p in paragraphs: # Go through all the fin-streamer elements and print the raw text
    text = p.get_text()
    print(text)

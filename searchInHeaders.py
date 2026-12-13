"""
'searchInHeaders' script is used to look for a specific word in headers.
Then script will return concerned header

Usage: searchInHeaders <url>
Example: searchInHeaders https://google.com
"""
import urllib.request as ulr
import argparse
from re import search
#
#
# Variables:
headers={
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/35.0.1916.47 Safari/537.36'
}

# regUrl = "https?:\/\/(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&//=]*)"

# Arguments:
parser = argparse.ArgumentParser(description="Search terms in remote server headers")
parser.add_argument("url", help="specify a valid url. [mandatory)")
parser.add_argument("-s", "--search", help="Specify term to look for in headers")

args = parser.parse_args()

# Functions:    
def get_headers(url,headers):
    req = ulr.Request(
    url, 
    data=None, 
    headers= headers
    )
    resp = ulr.urlopen(req)
    return resp.headers
    

def all():
    print('\n')
    print(get_headers(args.url,headers))
    exit()

    
def select(url, query):
    a = get_headers(url, headers)
    h= a.as_string().split('\n')
    for i in range(0, len(h)-1):
        if h[i].find(query) >= 0:
            print('\n')
            print(h[i], '\n')
        if i == len(h) - 1:
            print('\nNo ',query, ' header')

# Main:
if args.search is not None:
    print('\nLook for specific word in response headers for:\n==============================================\n','==>', args.url)
    select(args.url, args.search)
else:
    all()

#!/bin/python3
import requests
from pprint import pprint


URL = 'https://jsonmock.hackerrank.com/api/articles?page='


def topArticles(limit):
    # Write your code here
    page = 1
    total_pages = 1
    listed_articles = []

    while page <= total_pages:
        response = requests.get(f'{URL}{page}')
        # print(response.status_code)
        content = response.json()

        total_pages = content['total_pages']

        for article in content['data']:
            title = article.get('title', '')
            if title == '' or title is None:
                title = article.get('story_title', '')
            if title != '' and title is not None:
                if article['num_comments'] is None:
                    num_comments = 0
                else:
                    num_comments = article['num_comments']
                listed_articles.append((title, num_comments))

        page += 1

    responded_articles = list(reversed([
        a for a, c in sorted(listed_articles,
                             key=lambda ele: (ele[1], ele[0]))
    ]))
    return responded_articles[:limit]


if __name__ == '__main__':
    limit = int(input().strip())

    result = topArticles(limit)

    pprint(result)

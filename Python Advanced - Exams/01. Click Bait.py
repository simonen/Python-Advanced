suggested_links = list(map(int, input().split()))
featured_articles = list(map(int, input().split()))
target = int(input())
final_feed = []
needed_engagement = 0
collection = suggested_links

while suggested_links and featured_articles:
    link = suggested_links.pop(0)
    article = featured_articles.pop()
    rem = max(link, article) % min(link, article)
    final_rem = rem
    if link == article:
        final_rem = 0
    elif article > link:
        collection = featured_articles
    elif link > article:
        collection = suggested_links
        final_rem *= -1

    if rem != 0:
        collection.append(2 * rem)

    final_feed.append(final_rem)


feed_res = ', '.join([str(el) for el in final_feed])
total_engagement = sum(final_feed)

print(f"Final Feed: {feed_res}")

if total_engagement >= target:
    print(f"Goal achieved! Engagement Value: {total_engagement}")
if total_engagement < target:
    needed_engagement = target - total_engagement
    print(f"Goal not achieved! Short by: {needed_engagement}")
suggested_links = list(map(int, input().split()))
featured_articles = list(map(int, input().split()))
target = int(input())
final_feed = []

while suggested_links and featured_articles:
    link = suggested_links.pop(0)
    article = featured_articles.pop()
    rem = max(link, article) % min(link, article)
    if article > link:
        final_feed.append(rem)
        if rem != 0:
            featured_articles.append(rem * 2)
    elif link > article:
        final_feed.append(-rem)
        if rem != 0:
            suggested_links.append(rem * 2)
    else:
        final_feed.append(0)


feed_res = ', '.join([str(el) for el in final_feed])
total_engagement = sum(final_feed)

print(f"Final Feed: {feed_res}")

if total_engagement >= target:
    print(f"Goal achieved! Engagement Value: {total_engagement}")
if total_engagement < target:
    needed_engagement = target - total_engagement
    print(f"Goal not achieved! Short by: {needed_engagement}")

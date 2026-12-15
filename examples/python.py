import os

from crawlora_mastodon import MastodonClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with MastodonClient(api_key=api_key) as client:
    instance = client.instance(instance='mastodon.social')
    print('instance', instance)
    trends_tags = client.trends_tags(instance='mastodon.social', limit=5)
    print('trends_tags', trends_tags)

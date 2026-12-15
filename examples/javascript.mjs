import { MastodonClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MastodonClient({ apiKey });

  const instance = await client.instance({ instance: "mastodon.social" });
  console.log("instance", instance);
  const trendsTags = await client.trendsTags({ instance: "mastodon.social", limit: 5 });
  console.log("trendsTags", trendsTags);

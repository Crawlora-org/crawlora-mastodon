import { MastodonClient } from "../src/index.js";

const client = new MastodonClient({ apiKey: "test-key" });
void client.account({"id": "sample"});
void client.request("mastodon-account", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("mastodon-account", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("mastodon-account", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.account({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("mastodon-account", {"instance": "sample", "id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("mastodon-account", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.customEmojis();
void client.request("mastodon-custom-emojis");
// @ts-expect-error The selected operation requires its documented params.
void client.account();

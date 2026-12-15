use crawlora_mastodon::{Client, MastodonInstanceParams, ModelMastodonResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .mastodon
        .instance(MastodonInstanceParams {
            instance: Some("mastodon.social".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelMastodonResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}

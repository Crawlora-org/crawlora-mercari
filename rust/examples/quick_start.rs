use crawlora_mercari::{Client, MercariSearchParams, ModelMercariSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .mercari
        .search(MercariSearchParams {
            query: Some("camera".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelMercariSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}

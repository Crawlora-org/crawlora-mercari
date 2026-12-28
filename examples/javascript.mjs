import { MercariClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MercariClient({ apiKey });

  const search = await client.search({ query: "camera" });
  console.log("search", search);
  const autocomplete = await client.autocomplete({ query: "camera" });
  console.log("autocomplete", autocomplete);

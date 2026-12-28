import { MercariClient } from "../src/index.js";

const client = new MercariClient({ apiKey: "test-key" });
void client.autocomplete({"query": "sample"});
void client.request("mercari-autocomplete", {"query": "sample"});
const streamResponse: Promise<Response> = client.request("mercari-autocomplete", {"query": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("mercari-autocomplete", {"query": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.autocomplete({"query": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("mercari-autocomplete", {"query": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("mercari-autocomplete", {"query": "sample"}, { responseType: "text" });
void rawText;


void client.home();
void client.request("mercari-home");
// @ts-expect-error The selected operation requires its documented params.
void client.autocomplete();

import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class MercariClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-mercari-js/0.1.0" });
    this["autocomplete"] = (...args) => this.request("mercari-autocomplete", ...args);
    this["home"] = (...args) => this.request("mercari-home", ...args);
    this["item"] = (...args) => this.request("mercari-item", ...args);
    this["master"] = (...args) => this.request("mercari-master", ...args);
    this["search"] = (...args) => this.request("mercari-search", ...args);
  }
}

export { MercariClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default MercariClient;

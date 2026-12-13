"""UVP routing table: each vendor routed where its unique value proposition is strongest.
These are the same vendor categories government already buys through consolidated channels;
bundling them into one subscription is the product."""
UVP={
 "frozen-in-flames-llm":"Owned model, zero license issues, owner rules only, first-class default",
 "openai":"General reasoning, coding, multimodal breadth",
 "anthropic":"Long-context document analysis, nuanced instruction following",
 "gemini":"Massive-context multimodal, ecosystem integration",
 "mistral":"Open-weight fine-tunable enterprise tasks, cost efficiency",
 "cohere":"Enterprise RAG and retrieval precision",
}
BUNDLE={"name":"OneGov Intelligence Bundle","price_monthly":499,"includes":list(UVP),
 "metering":"per-request tokens and provider cost, owned-model requests at zero marginal provider cost",
 "value":"One subscription, one identity, one audit trail across vendors government already bought separately"}

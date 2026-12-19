"""A runnable agent and a reference for its optional settings.

Uncomment settings one at a time. Support depends on your model, API, and
installed LangChain version. Some advanced options need additional objects.
"""

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

load_dotenv()  # Reads OPENAI_API_KEY from .env.


def get_weather(city: str) -> str:
    """Return a sample weather report for a city."""
    return f"Example weather for {city}: sunny."


model = ChatOpenAI(
    model="gpt-6-luna",
    # temperature=0.7,              # Randomness; not supported by every model.
    # max_tokens=500,               # Limit generated tokens.
    # top_p=0.9,                    # Alternative sampling control.
    # reasoning_effort="none",      # Chat Completions reasoning setting.
    # reasoning={"effort": "low"},  # Responses API reasoning setting.
    # verbosity="low",              # Responses API output length.
    # use_responses_api=True,       # Use Responses instead of Chat Completions.
    # timeout=30,                   # Request timeout in seconds.
    # max_retries=2,                # Retries for eligible errors.
    # streaming=True,               # Stream model output.
    # stop=["END"],                 # Stop generation at a matching sequence.
    # api_key="...",                # Prefer OPENAI_API_KEY in .env.
    # base_url="https://...",       # Optional compatible API endpoint.
    # frequency_penalty=0.0,        # Penalize repeated tokens.
    # presence_penalty=0.0,         # Penalize previously used tokens.
    # seed=42,                      # Best-effort reproducibility when supported.
    # logprobs=True,                # Include token probabilities.
    # top_logprobs=3,               # Number of alternative token probabilities.
    # logit_bias={},                # Adjust probabilities for token IDs.
    # n=1,                          # Number of completions, where supported.
    # stream_usage=True,            # Include usage in streamed responses.
    # model_kwargs={},              # Extra model request parameters.
    # extra_body={},                # Extra JSON fields for compatible endpoints.
    # default_headers={},           # Additional HTTP headers.
    # default_query={},             # Additional HTTP query parameters.
    # organization="...",           # OpenAI organization ID.
    # tiktoken_model_name="...",    # Model name to use for token counting.
    # include_response_headers=True, # Include HTTP headers in response metadata.
    # service_tier="auto",          # Requested processing tier.
    # store=False,                  # Whether the API stores the response.
    # truncation="auto",            # Responses API truncation strategy.
    # use_previous_response_id=True, # Use server-side response continuation.
    # output_version="responses/v1", # Response message format.
    # disabled_params={},           # Disable unsupported API parameters.
    # context_management=[],        # Responses API context management.
    # include=[],                   # Additional Responses API fields.
    # prompt_cache_options={},      # Prompt cache options.
    # http_client=...,              # Custom synchronous HTTP client.
    # http_async_client=...,        # Custom asynchronous HTTP client.
    # http_socket_options=...,       # Custom socket options.
    # stream_chunk_timeout=30,      # Timeout between streaming chunks.
)

agent = create_agent(
    model=model,
    tools=[get_weather],
    system_prompt="You are a helpful assistant.",
    # middleware=[],                # Customize agent execution.
    # response_format=MySchema,     # Structured output schema.
    # state_schema=MyState,         # Additional agent state fields.
    # context_schema=MyContext,     # Runtime context schema.
    # checkpointer=my_checkpointer, # Save a conversation's state.
    # store=my_store,               # Data shared across conversations.
    # interrupt_before=["tools"],   # Pause before named graph nodes.
    # interrupt_after=["tools"],    # Pause after named graph nodes.
    # debug=True,                   # Print graph execution details.
    # name="weather_agent",         # Name the agent graph.
    # cache=my_cache,               # Graph execution cache.
    # transformers=[],              # Deprecated streaming option.
)

if __name__ == "__main__":
    result = agent.invoke({"messages": [{"role": "user", "content": "Hello!"}]})
    print(result["messages"][-1].text)

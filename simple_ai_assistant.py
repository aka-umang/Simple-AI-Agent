from openai import OpenAI
import requests

client=OpenAI(
  base_url="http://localhost:11434/v1",
  api_key="ollama_dummy_key"
)

response = client.chat.completions.create(
  model="qwen3:4b",
  messages=[
    {
      "role": "user", 
      "content": "Hello, can you tell me a joke? "
    }
  ]
)

message=response.choices[0].message
print(f"Assistant output: {message.content}")
print("\n")
print(f"Assistant reasoning: {message.reasoning}")


#---response of LLM---

# ChatCompletion(
#     id="chatcmpl-401",
#     choices=[
#         Choice(
#             finish_reason="stop",
#             index=0,
#             logprobs=None,
#             message=ChatCompletionMessage(
#                 content="Sure! Here's a quick and clean one for you:\n\n**Why don't scientists trust atoms?**  \n*Because they make up everything!* 😄\n\nHope that gave you a smile! Let me know if you'd like another. 😊",
#                 refusal=None,
#                 role="assistant",
#                 annotations=None,
#                 audio=None,
#                 function_call=None,
#                 tool_calls=None,
#                 reasoning='Okay, user just asked for a joke. Simple request but I should think about what kind of joke would work best. \n\nHmm... they didn\'t specify any theme, so probably wants something light and universally understandable. Maybe a pun? Or a classic short joke? \n\nI recall that "Why don\'t scientists trust atoms?" joke is pretty standard - it\'s clean, not too dark, and the punchline is a play on "atoms" sounding like "atoms" (wait no, actually it\'s "atoms" vs "atoms" - better double-check that). \n\nWait no, the classic is: "Why don\'t scientists trust atoms? Because they make up everything!" But that\'s a bit long for a quick joke. The shorter version is actually "Why don\'t scientists trust atoms? Because they make up everything!" ... no, the punchline is "they make up everything" meaning "they constitute everything" but also plays on "make up" as in "fabricate". \n\n*mental note* Better phrase it as: "Why don\'t scientists trust atoms? Because they make up everything!" - that\'s the standard one. \n\nUser seems casual, probably just wants a quick laugh. No indication they want dark humor or anything edgy. Should keep it family-friendly. \n\nAlso... should I add a smiley? Yeah, probably. People usually appreciate that for jokes. \n\n*double-checking* Is there any chance this joke is too niche? Nah, it\'s a staple. Alternative could be the "I\'m reading a book about anti-gravity..." but that\'s longer. This one\'s perfect. \n\nFinal decision: Go with the atoms joke, add a smiley, keep it short. User didn\'t ask for multiple jokes so one is enough. \n\n...and I should probably say "Here\'s one for you!" to make it feel personal. Yeah.\n',
#             ),
#         )
#     ],
#     created=1796251964,
#     model="qwen3:4b",
#     object="chat.completion",
#     metadata=None,
#     moderation=None,
#     service_tier=None,
#     system_fingerprint="fp_ollama",
#     usage=CompletionUsage(
#         completion_tokens=435,
#         prompt_tokens=20,
#         total_tokens=455,
#         completion_tokens_details=None,
#         prompt_tokens_details=PromptTokensDetails(
#             audio_tokens=None,
#             cache_write_tokens=None,
#             cached_tokens=0,
#             image_tokens=None,
#             text_tokens=None,
#         ),
#     ),
# )

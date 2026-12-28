from typing import List

def build_summary_request_text(retain_count: int, evicted_messages: List[str], in_context_messages: List[str]) -> str:
    if retain_count == 0:
        return "Please summarize the entire conversation history so far, as I am about to forget all prior messages. The conversation history is about to be evicted."
    else:
        if evicted_messages:
            evicted_text = "\n".join([f"Evicted message {i+1}: {msg}" for i, msg in enumerate(evicted_messages)])
        else:
            evicted_text = ""
        if in_context_messages:
            in_context_text = "\n".join([f"In-context message {i+1}: {msg}" for i, msg in enumerate(in_context_messages)])
        else:
            in_context_text = ""
        return f"Please summarize the conversation history, keeping in mind that I can only retain {retain_count} messages. The following messages are about to be evicted:\n{evicted_text}\nThe following messages remain in context:\n{in_context_text}"
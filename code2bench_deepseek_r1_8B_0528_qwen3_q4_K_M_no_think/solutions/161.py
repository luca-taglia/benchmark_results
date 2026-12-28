from typing import List

def chunk_sentences(
    sentences: List[str], max_chunk_size: int, overlap_sentences: int
) -> List[str]:
    if not sentences:
        return []
    
    chunks = []
    current_chunk = []
    current_length = 0
    
    for sentence in sentences:
        # Calculate the length of the current chunk with the new sentence
        if current_chunk:
            new_length = current_length + len(sentence) + 1  # +1 for the space
        else:
            new_length = len(sentence)
        
        # If adding the sentence would exceed max_chunk_size, finalize the current chunk and start a new one
        if new_length > max_chunk_size:
            if current_chunk:
                # Combine the sentences in the current chunk and add to chunks
                chunk_text = " ".join(current_chunk)
                chunks.append(chunk_text)
            # Start a new chunk with the current sentence
            current_chunk = [sentence]
            current_length = len(sentence)
        
        else:
            current_chunk.append(sentence)
            current_length = new_length
    
    # After the loop, add the last chunk if it's not empty
    if current_chunk:
        chunk_text = " ".join(current_chunk)
        chunks.append(chunk_text)
    
    return chunks
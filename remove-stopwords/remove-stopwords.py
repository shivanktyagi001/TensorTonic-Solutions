def remove_stopwords(tokens, stopwords):
    """
    Returns: list[str] - tokens with stopwords removed (preserve order)
    """
    # Your code here
    text = []
    for word in tokens:
        if( word  not in stopwords):
            text.append(word)
    return text 
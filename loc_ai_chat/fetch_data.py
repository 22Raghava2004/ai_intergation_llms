import wikipedia# this immport the wikipedia framework

def fetch_wiki_data(topic, num_docs):# this is used to search for the topic dfrom the wikipedia
    page = wikipedia.page(topic) # this gets tje info from wikipedia based on the topic u need
    content = page.content.split("\n")
    # this splits the content in a pages to paragraph

    data = [c for c in content if len(c.strip()) > 50][:num_docs]
# this will take the paragraph and sends to a data list if the 
    return data
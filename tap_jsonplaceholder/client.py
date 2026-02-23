from singer_sdk.streams import RESTStream

class JSONPlaceholderStream(RESTStream):
    url_base = "https://jsonplaceholder.typicode.com"

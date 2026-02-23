from tap_jsonplaceholder.streams import UsersStream
from tap_jsonplaceholder.streams import PostsStream
from tap_jsonplaceholder.streams import CommentsStream
from singer_sdk import Tap
from singer_sdk import Stream
from typing import List

class TapJsonPlaceHolder(Tap):
    name = "tap-jsonplaceholder"
    
    def discover_streams(self):
        return [UsersStream(self),
        PostsStream(self),
        CommentsStream(self)]

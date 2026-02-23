from singer_sdk import typing as th
from tap_jsonplaceholder.client import JSONPlaceholderStream

class UsersStream(JSONPlaceholderStream):
    name = "users"
    path = "/users"
    primary_keys = ["id"]
    
    schema = th.PropertiesList(
        th.Property("id", th.IntegerType),
        th.Property("name", th.StringType),
        th.Property("username", th.StringType),
        th.Property("email", th.StringType),
        th.Property("phone", th.StringType),
        th.Property("website", th.StringType),
    ).to_dict()

class PostsStream(JSONPlaceholderStream):
    name = "posts"
    path = "/posts"
    primary_keys = ["id"]

    schema = th.PropertiesList(
        th.Property("userId", th.IntegerType),
        th.Property("id", th.IntegerType),
        th.Property("title", th.StringType),
        th.Property("body", th.StringType),
    ).to_dict()

class CommentsStream(JSONPlaceholderStream):
    name = "comments"
    path = "/comments"
    primary_keys = ["id"]

    schema = th.PropertiesList(
        th.Property("postId", th.IntegerType),
        th.Property("id", th.IntegerType),
        th.Property("name", th.StringType),
        th.Property("email", th.StringType),
        th.Property("body", th.StringType),
    ).to_dict()

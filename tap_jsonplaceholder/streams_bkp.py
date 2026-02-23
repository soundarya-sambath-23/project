"""Stream type classes for tap-jsonplaceholder."""

from __future__ import annotations

from singer_sdk import typing as th  # JSON Schema typing helpers

from tap_jsonplaceholder.client import JsonPlaceHolderStream

# TODO: - Override `UsersStream` and `GroupsStream` with your own stream definition.
#       - Copy-paste as many times as needed to create multiple stream types.


class UsersStream(JsonPlaceHolderStream):
    """Define custom stream."""

    name = "users"
    path = "/users"
    primary_keys = ("id",)
    replication_key = None
    # Optionally, you may also use `schema_filepath` in place of `schema`:
    # schema_filepath = SCHEMAS_DIR / "users.json"
    schema = th.PropertiesList(
        th.Property("id", th.IntegerType),
        th.Property("name", th.StringType),
        th.Property("username", th.StringType),
        th.Property("email", th.StringType),
        th.Property("phone", th.StringType),
        th.Property("website", th.StringType),
    ).to_dict()

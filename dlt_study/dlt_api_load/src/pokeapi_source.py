import dlt
from dlt.sources.rest_api import rest_api_source


def get_declarative_source(base_url, page_limit, max_offset):
    return rest_api_source({
        "client": {
            "brase_url": base_url,
        },
        "resources": [
            {
                "name": "pokemon",
                "primary_key": "name",
                "write_disposition": "merge",
                "endpoint": {
                    "path": "pokemon",
                    "pharams": {
                        "limit": page_limit,
                    },
                    "paginator": {
                        "type": "offset",
                        "limit": page_limit,
                        "offset_param": "offset",
                        "limit_param": "limit",
                        "total_path": "count",
                        "maximum_offset": max_offset,
                    },
                    "data_selector": "results",
                },
            },
        ],
    })

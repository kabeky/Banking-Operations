from datetime import datetime
from typing import Any, Dict, List


def filter_by_state(
    list_of_dicts: List[Dict[str, Any]],
    state: str = "EXECUTED"
) -> List[Dict[str, Any]]:
    """Function which accepts a list of dictionaries and an optional value for the key 'state'."""
    filtered_list = []
    for operation in list_of_dicts:
        if "state" in operation and operation["state"] == state:
            filtered_list.append(operation)
    return filtered_list


transactions = [
    {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
    {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
    {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
    {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.419441"},
]


print(filter_by_state(transactions))


def sort_by_date(
    list_of_dicts: List[Dict[str, Any]],
    descending: bool = True
) -> List[Dict[str, Any]]:
    """Sorts a list of dictionaries by the 'date' key."""
    return sorted(list_of_dicts, key=lambda x: datetime.fromisoformat(x["date"]), reverse=descending)

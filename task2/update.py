from typing import List, Dict, Any, Union


def update(
    initial_meta: List[Dict[str, Any]],
    command: str,
    namespace: str,
    values: Union[str, List[str]],
    type: int = 1,
) -> List[Dict[str, Any]]:
    if not isinstance(values, list):
        values = [values]

    namespace_prefix = namespace + "::"
    relevant = [item for item in initial_meta if item["Name"].startswith(namespace_prefix)]
    other = [item for item in initial_meta if not item["Name"].startswith(namespace_prefix)]

    parsed = []
    for item in relevant:
        idx = int(item["Name"].split("::")[-1])
        parsed.append({"index": idx, "value": item["Value"], "type": item["Type"]})

    if command == "append":
        for val in values:
            exists = any(e["value"] == val and e["type"] == type for e in parsed)
            if not exists:
                parsed.append({"index": None, "value": val, "type": type})
    elif command == "delete":
        parsed = [e for e in parsed if e["value"] not in values]
    else:
        raise ValueError(f"Unsupported command: {command}")

    parsed_sorted = sorted(parsed, key=lambda x: (x["value"], x["type"]))
    for i, entry in enumerate(parsed_sorted, start=1):
        entry["index"] = i

    new_entries = []
    for e in parsed_sorted:
        new_entries.append({
            "Name": f"{namespace}::{e['index']}",
            "Type": e["type"],
            "Value": e["value"],
        })

    return other + new_entries
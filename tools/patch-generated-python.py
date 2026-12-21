#!/usr/bin/env python3
"""Adapt OpenAPI Generator's Python output to the public API and HTTPX."""

from pathlib import Path

CLIENT = Path(__file__).resolve().parents[1] / "python/client/biolevate_client"


def replace(path: Path, old: str, new: str, count: int = 1) -> None:
    text = path.read_text()
    if text.count(new) == count:
        return
    if text.count(old) != count:
        raise RuntimeError(
            f"Unexpected generator output in {path.name}: expected {count} occurrences of {old!r}"
        )
    path.write_text(text.replace(old, new))


def main() -> None:
    # Strip generator padding in Markdown tables and example payloads.
    root = CLIENT.parent
    for path in [root / "README.md", *root.glob("docs/*.md"), *root.glob("test/*.py")]:
        text = path.read_text()
        if path.name.endswith("Api.md") or path.name == "README.md":
            text = text.replace(
                "from pprint import pprint\n\n# Defining",
                "from pprint import pprint\nimport os\nfrom uuid import UUID\n\n# Defining",
            )
            text = text.replace(
                'configuration = biolevate_client.Configuration(\n    access_token = os.environ["BEARER_TOKEN"]\n)',
                'configuration.access_token = os.environ["BEARER_TOKEN"]',
            )
        path.write_text(
            "\n".join(line.rstrip() for line in text.splitlines()).rstrip() + "\n"
        )

    # from_dict builds a value for every key, marking omitted nullable fields
    # as explicitly null. Keep the conversions, but validate only supplied keys.
    for model in (CLIENT / "models").glob("*.py"):
        text = model.read_text()
        model.write_text(text.rstrip() + "\n")
        if "# set to None if " in text:
            replace(model, "_obj = cls.model_validate({", "values = {")
            replace(
                model,
                "        })\n        return _obj",
                "        }\n        return cls.model_validate({k: v for k, v in values.items() if k in obj})",
            )

    # HTTPX accepts (filename, binary stream or bytes, MIME type). Forward the
    # tuple intact so uploads can stream and retain the caller's content type.
    replace(
        CLIENT / "api/provider_items_api.py",
        "Tuple[StrictStr, StrictBytes]]",
        "Tuple[StrictStr, StrictBytes], Tuple[StrictStr, Any, StrictStr]]",
        count=3,
    )
    api_client = CLIENT / "api_client.py"
    replace(api_client, "from typing import Tuple,", "from typing import Any, Tuple,")
    replace(
        api_client, "Tuple[str, bytes]]],", "Tuple[str, bytes], Tuple[str, Any, str]]],"
    )
    replace(
        api_client,
        "            elif isinstance(v, tuple):\n                filename, filedata = v",
        """            elif isinstance(v, tuple):
                if len(v) == 3:
                    params.append((k, v))
                    continue
                filename, filedata = v""",
    )


if __name__ == "__main__":
    main()

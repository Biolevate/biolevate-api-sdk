"""Workspace selection and isolation."""

import asyncio
from uuid import UUID

import pytest
import respx
from httpx import Response

from biolevate import BiolevateClient


@pytest.mark.parametrize("workspace_id", ["", "invalid", "abc/../other"])
def test_invalid_workspace_is_rejected(base_url: str, token: str, workspace_id: str) -> None:
    with pytest.raises(ValueError, match="workspace_id"):
        BiolevateClient(base_url, token, workspace_id=workspace_id)


@pytest.mark.asyncio
@respx.mock
async def test_clients_keep_workspaces_separate(
    client: BiolevateClient, base_url: str, token: str, workspace_id: str
) -> None:
    other_id = UUID(int=2)
    for identifier, name in [(workspace_id, "first"), (other_id, "second")]:
        respx.get(f"{base_url}/api/core/workspaces/{identifier}/providers").mock(
            return_value=Response(200, json={"data": [{"name": name}]})
        )

    async with BiolevateClient(base_url + "/", token, workspace_id=other_id) as other:
        assert client.workspace_id == UUID(workspace_id)
        assert other.workspace_id == other_id
        first, second = await asyncio.gather(client.providers.list(), other.providers.list())
        assert first.data[0].name == "first"
        assert second.data[0].name == "second"

"""Workspace routes used by the mocked HTTP requests."""

import pytest


@pytest.fixture
def workspace_url(base_url: str, workspace_id: str) -> str:
    return f"{base_url}/api/core/workspaces/{workspace_id}"

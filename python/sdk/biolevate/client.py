"""High-level Biolevate client wrapper."""

from __future__ import annotations

from typing import TYPE_CHECKING
from uuid import UUID

from biolevate.resources.agent import AgentResource
from biolevate.resources.collections import CollectionsResource
from biolevate.resources.extraction import ExtractionResource
from biolevate.resources.files import FilesResource
from biolevate.resources.find_similar import FindSimilarResource
from biolevate.resources.multi_dimensional_extraction import MultiDimensionalExtractionResource
from biolevate.resources.provider_items import ProviderItemsResource
from biolevate.resources.providers import ProvidersResource
from biolevate.resources.question_answering import QuestionAnsweringResource

if TYPE_CHECKING:
    from biolevate_client import ApiClient


class BiolevateClient:
    """High-level client for interacting with the Biolevate API.

    This client wraps the generated low-level client and provides
    access to one workspace for the lifetime of the client.

    Example:
        ```python
        async with BiolevateClient(base_url="https://api.biolevate.com", token="...", workspace_id="...") as client:
            providers = await client.providers.list()
            for provider in providers.data:
                print(provider.name)
        ```
    """

    def __init__(self, base_url: str, token: str, *, workspace_id: str | UUID) -> None:
        """Initialize the Biolevate client.

        Args:
            base_url: The base URL of the Biolevate API.
            token: The authentication token.
            workspace_id: UUID of the workspace to use for all requests.
        """
        try:
            self._workspace_id = UUID(str(workspace_id))
        except ValueError as exc:
            raise ValueError("workspace_id must be a valid UUID") from exc
        self._base_url = base_url.rstrip("/")
        self._token = token
        self._client: ApiClient | None = None
        self._providers: ProvidersResource | None = None
        self._items: ProviderItemsResource | None = None
        self._files: FilesResource | None = None
        self._collections: CollectionsResource | None = None
        self._extraction: ExtractionResource | None = None
        self._mde: MultiDimensionalExtractionResource | None = None
        self._find_similar: FindSimilarResource | None = None
        self._qa: QuestionAnsweringResource | None = None
        self._agent: AgentResource | None = None

    @property
    def workspace_id(self) -> UUID:
        """Workspace selected for all requests made by this client."""
        return self._workspace_id

    def _get_client(self) -> ApiClient:
        """Get or create the underlying API client."""
        if self._client is None:
            from biolevate_client import ApiClient
            from biolevate_client.configuration import Configuration

            config = Configuration(
                host=self._base_url,
                access_token=self._token,
            )
            self._client = ApiClient(config)
        return self._client

    @property
    def providers(self) -> ProvidersResource:
        """Access the providers resource for managing storage providers."""
        if self._providers is None:
            self._providers = ProvidersResource(self._get_client(), self._workspace_id)
        return self._providers

    @property
    def items(self) -> ProviderItemsResource:
        """Access the provider items resource for managing files/folders within providers."""
        if self._items is None:
            self._items = ProviderItemsResource(self._get_client(), self._workspace_id)
        return self._items

    @property
    def files(self) -> FilesResource:
        """Access the files resource for managing indexed files."""
        if self._files is None:
            self._files = FilesResource(self._get_client(), self._workspace_id)
        return self._files

    @property
    def collections(self) -> CollectionsResource:
        """Access the collections resource for managing file collections."""
        if self._collections is None:
            self._collections = CollectionsResource(self._get_client(), self._workspace_id)
        return self._collections

    @property
    def extraction(self) -> ExtractionResource:
        """Access the extraction resource for metadata extraction jobs."""
        if self._extraction is None:
            self._extraction = ExtractionResource(self._get_client(), self._workspace_id)
        return self._extraction

    @property
    def mde(self) -> MultiDimensionalExtractionResource:
        """Access the multi-dimensional extraction resource for entity extraction jobs."""
        if self._mde is None:
            self._mde = MultiDimensionalExtractionResource(self._get_client(), self._workspace_id)
        return self._mde

    @property
    def find_similar(self) -> FindSimilarResource:
        """Access the find-similar resource for local and remote matching jobs."""
        if self._find_similar is None:
            self._find_similar = FindSimilarResource(self._get_client(), self._workspace_id)
        return self._find_similar

    @property
    def qa(self) -> QuestionAnsweringResource:
        """Access the question answering resource for QA jobs."""
        if self._qa is None:
            self._qa = QuestionAnsweringResource(self._get_client(), self._workspace_id)
        return self._qa

    @property
    def agent(self) -> AgentResource:
        """Access the agent resource for conversational agent jobs."""
        if self._agent is None:
            self._agent = AgentResource(self._get_client(), self._workspace_id)
        return self._agent

    async def __aenter__(self) -> BiolevateClient:
        """Enter async context."""
        return self

    async def __aexit__(self, exc_type: type | None, exc_val: Exception | None, exc_tb: object) -> None:
        """Exit async context and close the client."""
        if self._client is not None:
            await self._client.close()

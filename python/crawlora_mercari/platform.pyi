from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelMercariSearchResponseDoc = TypedDict('ModelMercariSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMercariSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMercariSearchResponse = TypedDict('ModelMercariSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelMercariItemSummary]],
    'query': NotRequired[str],
    'total_results': NotRequired[int],
}, total=False)

ModelMercariItemSummary = TypedDict('ModelMercariItemSummary', {
    'condition_code': NotRequired[int],
    'created_at_unix': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'num_likes': NotRequired[int],
    'original_price_cents': NotRequired[int],
    'price_cents': NotRequired[int],
    'seller_id': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'title': NotRequired[str],
    'updated_at_unix': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelMercariMasterResponseDoc = TypedDict('ModelMercariMasterResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMercariMasterResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMercariMasterResponse = TypedDict('ModelMercariMasterResponse', {
    'brands': NotRequired[list[ModelMercariBrand]],
    'categories': NotRequired[list[ModelMercariCategory]],
    'extras': NotRequired[dict[str, Any]],
    'sizes': NotRequired[list[ModelMercariSize]],
}, total=False)

ModelMercariSize = TypedDict('ModelMercariSize', {
    'code': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'short_name': NotRequired[str],
}, total=False)

ModelMercariCategory = TypedDict('ModelMercariCategory', {
    'extras': NotRequired[dict[str, Any]],
    'icon_url': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'parent_id': NotRequired[int],
}, total=False)

ModelMercariBrand = TypedDict('ModelMercariBrand', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelMercariItemDetailResponse = TypedDict('ModelMercariItemDetailResponse', {
    'category_code': NotRequired[int],
    'condition_code': NotRequired[int],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'hashtags': NotRequired[list[str]],
    'id': NotRequired[str],
    'photos': NotRequired[list[str]],
    'price_cents': NotRequired[int],
    'shipping_from_state': NotRequired[str],
    'similar_items': NotRequired[list[ModelMercariItemSummary]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMercariHomeResponseDoc = TypedDict('ModelMercariHomeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMercariHomeResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMercariHomeResponse = TypedDict('ModelMercariHomeResponse', {
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelMercariItemSummary]],
}, total=False)

ModelMercariAutocompleteResponseDoc = TypedDict('ModelMercariAutocompleteResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMercariAutocompleteResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMercariAutocompleteResponse = TypedDict('ModelMercariAutocompleteResponse', {
    'query': NotRequired[str],
    'suggestions': NotRequired[list[str]],
}, total=False)

MercariAutocompleteResponse = ModelMercariAutocompleteResponseDoc
MercariAutocompleteParams = TypedDict('MercariAutocompleteParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
}, total=False)

MercariHomeResponse = ModelMercariHomeResponseDoc
MercariHomeParams = TypedDict('MercariHomeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

MercariItemResponse = ModelMercariItemDetailResponse
MercariItemParams = TypedDict('MercariItemParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

MercariMasterResponse = ModelMercariMasterResponseDoc
MercariMasterParams = TypedDict('MercariMasterParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

MercariSearchResponse = ModelMercariSearchResponseDoc
MercariSearchParams = TypedDict('MercariSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'category_ids': NotRequired[str],
    'brand_ids': NotRequired[str],
    'max_price_cents': NotRequired[int],
}, total=False)

class MercariGroup:
    @overload
    def autocomplete(self, **params: Unpack[MercariAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def autocomplete(self, **params: Unpack[MercariAutocompleteTextResponseParams]) -> str: ...
    @overload
    def autocomplete(self, **params: Unpack[MercariAutocompleteDefaultParams]) -> MercariAutocompleteResponse: ...
    @overload
    def home(self, **params: Unpack[MercariHomeStreamParams]) -> BinaryIO: ...
    @overload
    def home(self, **params: Unpack[MercariHomeTextResponseParams]) -> str: ...
    @overload
    def home(self, **params: Unpack[MercariHomeDefaultParams]) -> MercariHomeResponse: ...
    @overload
    def item(self, **params: Unpack[MercariItemStreamParams]) -> BinaryIO: ...
    @overload
    def item(self, **params: Unpack[MercariItemTextResponseParams]) -> str: ...
    @overload
    def item(self, **params: Unpack[MercariItemDefaultParams]) -> MercariItemResponse: ...
    @overload
    def master(self, **params: Unpack[MercariMasterStreamParams]) -> BinaryIO: ...
    @overload
    def master(self, **params: Unpack[MercariMasterTextResponseParams]) -> str: ...
    @overload
    def master(self, **params: Unpack[MercariMasterDefaultParams]) -> MercariMasterResponse: ...
    @overload
    def search(self, **params: Unpack[MercariSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[MercariSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[MercariSearchDefaultParams]) -> MercariSearchResponse: ...

OperationId = Literal[
    'mercari-autocomplete',
    'mercari-home',
    'mercari-item',
    'mercari-master',
    'mercari-search',
]

class CrawloraClient:
    mercari: MercariGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mercari-autocomplete'],
        params: MercariAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MercariAutocompleteResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mercari-home'],
        params: MercariHomeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MercariHomeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mercari-item'],
        params: MercariItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MercariItemResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mercari-master'],
        params: MercariMasterParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MercariMasterResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mercari-search'],
        params: MercariSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MercariSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['mercari-autocomplete'],
        params: MercariAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MercariAutocompleteResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mercari-home'],
        params: MercariHomeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MercariHomeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mercari-item'],
        params: MercariItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MercariItemResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mercari-master'],
        params: MercariMasterParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MercariMasterResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mercari-search'],
        params: MercariSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MercariSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class MercariClient(CrawloraClient):
    def __enter__(self) -> MercariClient: ...
    @overload
    def autocomplete(self, **params: Unpack[MercariAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def autocomplete(self, **params: Unpack[MercariAutocompleteTextResponseParams]) -> str: ...
    @overload
    def autocomplete(self, **params: Unpack[MercariAutocompleteDefaultParams]) -> MercariAutocompleteResponse: ...
    @overload
    def home(self, **params: Unpack[MercariHomeStreamParams]) -> BinaryIO: ...
    @overload
    def home(self, **params: Unpack[MercariHomeTextResponseParams]) -> str: ...
    @overload
    def home(self, **params: Unpack[MercariHomeDefaultParams]) -> MercariHomeResponse: ...
    @overload
    def item(self, **params: Unpack[MercariItemStreamParams]) -> BinaryIO: ...
    @overload
    def item(self, **params: Unpack[MercariItemTextResponseParams]) -> str: ...
    @overload
    def item(self, **params: Unpack[MercariItemDefaultParams]) -> MercariItemResponse: ...
    @overload
    def master(self, **params: Unpack[MercariMasterStreamParams]) -> BinaryIO: ...
    @overload
    def master(self, **params: Unpack[MercariMasterTextResponseParams]) -> str: ...
    @overload
    def master(self, **params: Unpack[MercariMasterDefaultParams]) -> MercariMasterResponse: ...
    @overload
    def search(self, **params: Unpack[MercariSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[MercariSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[MercariSearchDefaultParams]) -> MercariSearchResponse: ...

class AsyncMercariClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncMercariClient: ...
    mercari: _AsyncMercariGroup
    @overload
    async def autocomplete(self, **params: Unpack[MercariAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def autocomplete(self, **params: Unpack[MercariAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def autocomplete(self, **params: Unpack[MercariAutocompleteDefaultParams]) -> MercariAutocompleteResponse: ...
    @overload
    async def home(self, **params: Unpack[MercariHomeStreamParams]) -> BinaryIO: ...
    @overload
    async def home(self, **params: Unpack[MercariHomeTextResponseParams]) -> str: ...
    @overload
    async def home(self, **params: Unpack[MercariHomeDefaultParams]) -> MercariHomeResponse: ...
    @overload
    async def item(self, **params: Unpack[MercariItemStreamParams]) -> BinaryIO: ...
    @overload
    async def item(self, **params: Unpack[MercariItemTextResponseParams]) -> str: ...
    @overload
    async def item(self, **params: Unpack[MercariItemDefaultParams]) -> MercariItemResponse: ...
    @overload
    async def master(self, **params: Unpack[MercariMasterStreamParams]) -> BinaryIO: ...
    @overload
    async def master(self, **params: Unpack[MercariMasterTextResponseParams]) -> str: ...
    @overload
    async def master(self, **params: Unpack[MercariMasterDefaultParams]) -> MercariMasterResponse: ...
    @overload
    async def search(self, **params: Unpack[MercariSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[MercariSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[MercariSearchDefaultParams]) -> MercariSearchResponse: ...

class _AsyncMercariGroup:
    @overload
    async def autocomplete(self, **params: Unpack[MercariAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def autocomplete(self, **params: Unpack[MercariAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def autocomplete(self, **params: Unpack[MercariAutocompleteDefaultParams]) -> MercariAutocompleteResponse: ...
    @overload
    async def home(self, **params: Unpack[MercariHomeStreamParams]) -> BinaryIO: ...
    @overload
    async def home(self, **params: Unpack[MercariHomeTextResponseParams]) -> str: ...
    @overload
    async def home(self, **params: Unpack[MercariHomeDefaultParams]) -> MercariHomeResponse: ...
    @overload
    async def item(self, **params: Unpack[MercariItemStreamParams]) -> BinaryIO: ...
    @overload
    async def item(self, **params: Unpack[MercariItemTextResponseParams]) -> str: ...
    @overload
    async def item(self, **params: Unpack[MercariItemDefaultParams]) -> MercariItemResponse: ...
    @overload
    async def master(self, **params: Unpack[MercariMasterStreamParams]) -> BinaryIO: ...
    @overload
    async def master(self, **params: Unpack[MercariMasterTextResponseParams]) -> str: ...
    @overload
    async def master(self, **params: Unpack[MercariMasterDefaultParams]) -> MercariMasterResponse: ...
    @overload
    async def search(self, **params: Unpack[MercariSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[MercariSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[MercariSearchDefaultParams]) -> MercariSearchResponse: ...

MercariAutocompleteDefaultParams = TypedDict('MercariAutocompleteDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
}, total=False)

MercariAutocompleteTextResponseParams = TypedDict('MercariAutocompleteTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
}, total=False)

MercariAutocompleteStreamParams = TypedDict('MercariAutocompleteStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
}, total=False)

MercariHomeDefaultParams = TypedDict('MercariHomeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

MercariHomeTextResponseParams = TypedDict('MercariHomeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

MercariHomeStreamParams = TypedDict('MercariHomeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

MercariItemDefaultParams = TypedDict('MercariItemDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

MercariItemTextResponseParams = TypedDict('MercariItemTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

MercariItemStreamParams = TypedDict('MercariItemStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

MercariMasterDefaultParams = TypedDict('MercariMasterDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

MercariMasterTextResponseParams = TypedDict('MercariMasterTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

MercariMasterStreamParams = TypedDict('MercariMasterStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

MercariSearchDefaultParams = TypedDict('MercariSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'category_ids': NotRequired[str],
    'brand_ids': NotRequired[str],
    'max_price_cents': NotRequired[int],
}, total=False)

MercariSearchTextResponseParams = TypedDict('MercariSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'category_ids': NotRequired[str],
    'brand_ids': NotRequired[str],
    'max_price_cents': NotRequired[int],
}, total=False)

MercariSearchStreamParams = TypedDict('MercariSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'category_ids': NotRequired[str],
    'brand_ids': NotRequired[str],
    'max_price_cents': NotRequired[int],
}, total=False)

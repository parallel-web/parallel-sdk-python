# Shared Types

```python
from parallel.types import (
    AdvancedVerticalSearchSettings,
    CoordinatesLocation,
    ErrorObject,
    ErrorResponse,
    NamedPlaceLocation,
    SourcePolicy,
    Warning,
)
```

# Parallel

Types:

```python
from parallel.types import (
    AdvancedExtractSettings,
    AdvancedSearchSettings,
    ExcerptSettings,
    ExtractError,
    ExtractResponse,
    ExtractResult,
    FetchPolicy,
    FullContentSettings,
    SearchResult,
    UsageItem,
    WebSearchResult,
)
```

Methods:

- <code title="post /v1/extract">client.<a href="./src/parallel/_client.py">extract</a>(\*\*<a href="src/parallel/types/client_extract_params.py">params</a>) -> <a href="./src/parallel/types/extract_response.py">ExtractResponse</a></code>
- <code title="post /v1/search">client.<a href="./src/parallel/_client.py">search</a>(\*\*<a href="src/parallel/types/client_search_params.py">params</a>) -> <a href="./src/parallel/types/search_result.py">SearchResult</a></code>

# [Responses](src/parallel/resources/responses/api.md)

# Decisions

Types:

```python
from parallel.types import (
    AdvancedDecisionSettings,
    DecisionRequest,
    DecisionResponse,
    DecisionState,
)
```

Methods:

- <code title="post /v1/decisions">client.decisions.<a href="./src/parallel/resources/decisions.py">create</a>(\*\*<a href="src/parallel/types/decision_create_params.py">params</a>) -> <a href="./src/parallel/types/decision_response.py">DecisionResponse</a></code>

# Flights

Types:

```python
from parallel.types import (
    AdvancedFlightSearchSettings,
    FlightCodeshare,
    FlightCodeshareFare,
    FlightLayoverResult,
    FlightLegResult,
    FlightSearchRequest,
    FlightSearchResponse,
    FlightSearchResult,
    FlightSegmentResult,
    HourWindow,
)
```

Methods:

- <code title="post /v1/flights/search">client.flights.<a href="./src/parallel/resources/flights.py">search</a>(\*\*<a href="src/parallel/types/flight_search_params.py">params</a>) -> <a href="./src/parallel/types/flight_search_response.py">FlightSearchResponse</a></code>

# Hotels

Types:

```python
from parallel.types import HotelOffer, HotelSearchRequest, HotelSearchResponse, HotelSearchResult
```

Methods:

- <code title="post /v1/hotels/search">client.hotels.<a href="./src/parallel/resources/hotels.py">search</a>(\*\*<a href="src/parallel/types/hotel_search_params.py">params</a>) -> <a href="./src/parallel/types/hotel_search_response.py">HotelSearchResponse</a></code>

# Images

Types:

```python
from parallel.types import (
    AdvancedImageSearchSettings,
    ImageSearchRequest,
    ImageSearchResponse,
    ImageSearchResult,
    ImageSourcePolicy,
)
```

Methods:

- <code title="post /v1/images/search">client.images.<a href="./src/parallel/resources/images.py">search</a>(\*\*<a href="src/parallel/types/image_search_params.py">params</a>) -> <a href="./src/parallel/types/image_search_response.py">ImageSearchResponse</a></code>

# Places

Types:

```python
from parallel.types import (
    HourInterval,
    PlaceSearchRequest,
    PlaceSearchResponse,
    PlaceSearchResult,
    WeeklyHours,
)
```

Methods:

- <code title="post /v1/places/search">client.places.<a href="./src/parallel/resources/places.py">search</a>(\*\*<a href="src/parallel/types/place_search_params.py">params</a>) -> <a href="./src/parallel/types/place_search_response.py">PlaceSearchResponse</a></code>

# Shopping

Types:

```python
from parallel.types import (
    AdvancedProductSearchSettings,
    ProductOffer,
    ProductSearchRequest,
    ProductSearchResponse,
    ProductSearchResult,
)
```

Methods:

- <code title="post /v1/shopping/search">client.shopping.<a href="./src/parallel/resources/shopping.py">search</a>(\*\*<a href="src/parallel/types/shopping_search_params.py">params</a>) -> <a href="./src/parallel/types/product_search_response.py">ProductSearchResponse</a></code>

# TaskRun

Types:

```python
from parallel.types import (
    AutoSchema,
    Citation,
    ErrorEvent,
    FieldBasis,
    JsonSchema,
    McpServer,
    McpToolCall,
    RunInput,
    TaskAdvancedSettings,
    TaskRun,
    TaskRunEvent,
    TaskRunJsonOutput,
    TaskRunProgressMessageEvent,
    TaskRunProgressStatsEvent,
    TaskRunResult,
    TaskRunSourceStats,
    TaskRunTextOutput,
    TaskSpec,
    TextSchema,
    Webhook,
    TaskRunEventsResponse,
)
```

Methods:

- <code title="post /v1/tasks/runs">client.task_run.<a href="./src/parallel/resources/task_run.py">create</a>(\*\*<a href="src/parallel/types/task_run_create_params.py">params</a>) -> <a href="./src/parallel/types/task_run.py">TaskRun</a></code>
- <code title="get /v1/tasks/runs/{run_id}">client.task_run.<a href="./src/parallel/resources/task_run.py">retrieve</a>(run_id) -> <a href="./src/parallel/types/task_run.py">TaskRun</a></code>
- <code title="get /v1/tasks/runs/{run_id}/events">client.task_run.<a href="./src/parallel/resources/task_run.py">events</a>(run_id) -> <a href="./src/parallel/types/task_run_events_response.py">TaskRunEventsResponse</a></code>
- <code title="get /v1/tasks/runs/{run_id}/result">client.task_run.<a href="./src/parallel/resources/task_run.py">result</a>(run_id, \*\*<a href="src/parallel/types/task_run_result_params.py">params</a>) -> <a href="./src/parallel/types/task_run_result.py">TaskRunResult</a></code>
- <code title="get /v1/tasks/runs/{run_id}/input">client.task_run.<a href="./src/parallel/resources/task_run.py">retrieve_input</a>(run_id) -> <a href="./src/parallel/types/run_input.py">RunInput</a></code>

# TaskGroup

Types:

```python
from parallel.types import (
    TaskGroup,
    TaskGroupRunResponse,
    TaskGroupStatus,
    TaskGroupStatusEvent,
    TaskGroupEventsResponse,
    TaskGroupGetRunsResponse,
)
```

Methods:

- <code title="post /v1/tasks/groups">client.task_group.<a href="./src/parallel/resources/task_group.py">create</a>(\*\*<a href="src/parallel/types/task_group_create_params.py">params</a>) -> <a href="./src/parallel/types/task_group.py">TaskGroup</a></code>
- <code title="get /v1/tasks/groups/{taskgroup_id}">client.task_group.<a href="./src/parallel/resources/task_group.py">retrieve</a>(task_group_id) -> <a href="./src/parallel/types/task_group.py">TaskGroup</a></code>
- <code title="post /v1/tasks/groups/{taskgroup_id}/runs">client.task_group.<a href="./src/parallel/resources/task_group.py">add_runs</a>(task_group_id, \*\*<a href="src/parallel/types/task_group_add_runs_params.py">params</a>) -> <a href="./src/parallel/types/task_group_run_response.py">TaskGroupRunResponse</a></code>
- <code title="get /v1/tasks/groups/{taskgroup_id}/events">client.task_group.<a href="./src/parallel/resources/task_group.py">events</a>(task_group_id, \*\*<a href="src/parallel/types/task_group_events_params.py">params</a>) -> <a href="./src/parallel/types/task_group_events_response.py">TaskGroupEventsResponse</a></code>
- <code title="get /v1/tasks/groups/{taskgroup_id}/runs">client.task_group.<a href="./src/parallel/resources/task_group.py">get_runs</a>(task_group_id, \*\*<a href="src/parallel/types/task_group_get_runs_params.py">params</a>) -> <a href="./src/parallel/types/task_group_get_runs_response.py">TaskGroupGetRunsResponse</a></code>
- <code title="get /v1/tasks/groups/{taskgroup_id}/runs/{run_id}">client.task_group.<a href="./src/parallel/resources/task_group.py">retrieve_run</a>(run_id, \*, task_group_id) -> <a href="./src/parallel/types/task_run.py">TaskRun</a></code>

# Monitor

Types:

```python
from parallel.types import (
    AdvancedMonitorSettings,
    CreateMonitorRequest,
    Monitor,
    MonitorCompletionEvent,
    MonitorErrorEvent,
    MonitorEventStreamEvent,
    MonitorEventStreamResponseSettings,
    MonitorEventStreamSettings,
    MonitorSnapshotEvent,
    MonitorSnapshotOutput,
    MonitorSnapshotResponseSettings,
    MonitorSnapshotSettings,
    MonitorWebhook,
    PaginatedMonitorEvents,
    PaginatedMonitorResponse,
    UpdateMonitorEventStreamSettings,
    UpdateMonitorRequest,
)
```

Methods:

- <code title="post /v1/monitors">client.monitor.<a href="./src/parallel/resources/monitor.py">create</a>(\*\*<a href="src/parallel/types/monitor_create_params.py">params</a>) -> <a href="./src/parallel/types/monitor.py">Monitor</a></code>
- <code title="get /v1/monitors/{monitor_id}">client.monitor.<a href="./src/parallel/resources/monitor.py">retrieve</a>(monitor_id) -> <a href="./src/parallel/types/monitor.py">Monitor</a></code>
- <code title="post /v1/monitors/{monitor_id}/update">client.monitor.<a href="./src/parallel/resources/monitor.py">update</a>(monitor_id, \*\*<a href="src/parallel/types/monitor_update_params.py">params</a>) -> <a href="./src/parallel/types/monitor.py">Monitor</a></code>
- <code title="get /v1/monitors">client.monitor.<a href="./src/parallel/resources/monitor.py">list</a>(\*\*<a href="src/parallel/types/monitor_list_params.py">params</a>) -> <a href="./src/parallel/types/paginated_monitor_response.py">PaginatedMonitorResponse</a></code>
- <code title="post /v1/monitors/{monitor_id}/cancel">client.monitor.<a href="./src/parallel/resources/monitor.py">cancel</a>(monitor_id) -> <a href="./src/parallel/types/monitor.py">Monitor</a></code>
- <code title="get /v1/monitors/{monitor_id}/events">client.monitor.<a href="./src/parallel/resources/monitor.py">events</a>(monitor_id, \*\*<a href="src/parallel/types/monitor_events_params.py">params</a>) -> <a href="./src/parallel/types/paginated_monitor_events.py">PaginatedMonitorEvents</a></code>
- <code title="post /v1/monitors/{monitor_id}/trigger">client.monitor.<a href="./src/parallel/resources/monitor.py">trigger</a>(monitor_id) -> None</code>

# [Beta](src/parallel/resources/beta/api.md)

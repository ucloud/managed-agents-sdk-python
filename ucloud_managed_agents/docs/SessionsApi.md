# ucloud_managed_agents.SessionsApi

All URIs are relative to *https://console.amanager.cn*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_session_resource**](SessionsApi.md#add_session_resource) | **POST** /v1/sessions/{id}/resources | 挂载文件到 Session
[**cancel_session_task**](SessionsApi.md#cancel_session_task) | **POST** /v1/sessions/{id}/tasks/{task_id}/cancel | 停止后台任务
[**create_session**](SessionsApi.md#create_session) | **POST** /v1/sessions | 创建 Session
[**delete_session**](SessionsApi.md#delete_session) | **DELETE** /v1/sessions/{id} | 删除 Session
[**get_session**](SessionsApi.md#get_session) | **GET** /v1/sessions/{id} | 查询 Session 详情
[**get_session_task**](SessionsApi.md#get_session_task) | **GET** /v1/sessions/{id}/tasks/{task_id} | 查询后台任务
[**get_session_usage**](SessionsApi.md#get_session_usage) | **GET** /v1/sessions/{id}/usage | 查询 Session 用量
[**get_turn**](SessionsApi.md#get_turn) | **GET** /v1/sessions/{id}/turns/{input_event_id} | 查询会话一轮的结果
[**list_events**](SessionsApi.md#list_events) | **GET** /v1/sessions/{id}/events | 查询会话事件
[**list_session_resources**](SessionsApi.md#list_session_resources) | **GET** /v1/sessions/{id}/resources | 查询 Session 挂载资源
[**list_session_tasks**](SessionsApi.md#list_session_tasks) | **GET** /v1/sessions/{id}/tasks | 查询 Session 后台任务
[**list_sessions**](SessionsApi.md#list_sessions) | **GET** /v1/sessions | 查询 Session 列表
[**send_event**](SessionsApi.md#send_event) | **POST** /v1/sessions/{id}/events | 发送会话事件
[**session_observability**](SessionsApi.md#session_observability) | **GET** /v1/sessions/{id}/observability | 获取会话观测数据
[**session_trace_links**](SessionsApi.md#session_trace_links) | **GET** /v1/sessions/{id}/trace_links | 获取会话 Trace 链接
[**stream_events**](SessionsApi.md#stream_events) | **GET** /v1/sessions/{id}/events/stream | 流式获取会话事件


# **add_session_resource**
> ResponseSessionResource add_session_resource(id, request_resource_input, idempotency_key=idempotency_key)

挂载文件到 Session

POST /v1/sessions/:id/resources：把已上传的文件挂载到 Session。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_resource_input import RequestResourceInput
from ucloud_managed_agents.models.response_session_resource import ResponseSessionResource
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 
    request_resource_input = ucloud_managed_agents.RequestResourceInput() # RequestResourceInput | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 挂载文件到 Session
        api_response = api_instance.add_session_resource(id, request_resource_input, idempotency_key=idempotency_key)
        print("The response of SessionsApi->add_session_resource:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->add_session_resource: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **request_resource_input** | [**RequestResourceInput**](RequestResourceInput.md)|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseSessionResource**](ResponseSessionResource.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 挂载文件到 Session |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**409** | Managed Agents API 错误 |  -  |
**410** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **cancel_session_task**
> ResponseTask cancel_session_task(id, task_id)

停止后台任务

POST /v1/sessions/:id/tasks/:task_id/cancel：请求停止一个运行中的任务。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_task import ResponseTask
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 
    task_id = 'task_id_example' # str | 

    try:
        # 停止后台任务
        api_response = api_instance.cancel_session_task(id, task_id)
        print("The response of SessionsApi->cancel_session_task:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->cancel_session_task: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **task_id** | **str**|  | 

### Return type

[**ResponseTask**](ResponseTask.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 停止后台任务 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**410** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_session**
> ResponseSession create_session(request_session_create, idempotency_key=idempotency_key)

创建 Session

POST /v1/sessions：用一个 Agent 版本和环境创建 Session。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_session_create import RequestSessionCreate
from ucloud_managed_agents.models.response_session import ResponseSession
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    request_session_create = ucloud_managed_agents.RequestSessionCreate() # RequestSessionCreate | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 创建 Session
        api_response = api_instance.create_session(request_session_create, idempotency_key=idempotency_key)
        print("The response of SessionsApi->create_session:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->create_session: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_session_create** | [**RequestSessionCreate**](RequestSessionCreate.md)|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseSession**](ResponseSession.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 创建 Session |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**409** | Managed Agents API 错误 |  -  |
**429** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_session**
> ResponseSessionDeleted delete_session(id, idempotency_key=idempotency_key)

删除 Session

DELETE /v1/sessions/:id：删除已归档的 Session。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_session_deleted import ResponseSessionDeleted
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 删除 Session
        api_response = api_instance.delete_session(id, idempotency_key=idempotency_key)
        print("The response of SessionsApi->delete_session:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->delete_session: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseSessionDeleted**](ResponseSessionDeleted.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 删除 Session |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**409** | Managed Agents API 错误 |  -  |
**410** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_session**
> ResponseSession get_session(id)

查询 Session 详情

GET /v1/sessions/:id：读取一个 Session 及其环境状态。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_session import ResponseSession
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 

    try:
        # 查询 Session 详情
        api_response = api_instance.get_session(id)
        print("The response of SessionsApi->get_session:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->get_session: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**ResponseSession**](ResponseSession.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Session 详情 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**410** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_session_task**
> ResponseTask get_session_task(id, task_id)

查询后台任务

GET /v1/sessions/:id/tasks/:task_id：查询一个任务的状态和输出的最后一段。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_task import ResponseTask
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 
    task_id = 'task_id_example' # str | 

    try:
        # 查询后台任务
        api_response = api_instance.get_session_task(id, task_id)
        print("The response of SessionsApi->get_session_task:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->get_session_task: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **task_id** | **str**|  | 

### Return type

[**ResponseTask**](ResponseTask.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询后台任务 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**410** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_session_usage**
> ResponseSessionUsage get_session_usage(id)

查询 Session 用量

GET /v1/sessions/:id/usage：Session 的模型 token 用量，合计与每一轮。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_session_usage import ResponseSessionUsage
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 

    try:
        # 查询 Session 用量
        api_response = api_instance.get_session_usage(id)
        print("The response of SessionsApi->get_session_usage:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->get_session_usage: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**ResponseSessionUsage**](ResponseSessionUsage.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Session 用量 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**410** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_turn**
> ResponseTurn get_turn(id, input_event_id, wait_ms=wait_ms)

查询会话一轮的结果

GET /v1/sessions/:id/turns/:input_event_id：读取指定输入的服务端状态和回复。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_turn import ResponseTurn
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 
    input_event_id = 'input_event_id_example' # str | 
    wait_ms = 0 # int |  (optional) (default to 0)

    try:
        # 查询会话一轮的结果
        api_response = api_instance.get_turn(id, input_event_id, wait_ms=wait_ms)
        print("The response of SessionsApi->get_turn:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->get_turn: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **input_event_id** | **str**|  | 
 **wait_ms** | **int**|  | [optional] [default to 0]

### Return type

[**ResponseTurn**](ResponseTurn.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询会话一轮的结果 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**410** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_events**
> ResponseEventList list_events(id, limit=limit, page=page, order=order, types=types)

查询会话事件

GET /v1/sessions/:id/events：分页读取持久化的事件历史。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_event_list import ResponseEventList
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 
    limit = 20 # int |  (optional) (default to 20)
    page = 'page_example' # str |  (optional)
    order = 'asc' # str |  (optional) (default to 'asc')
    types = ['types_example'] # List[str] |  (optional)

    try:
        # 查询会话事件
        api_response = api_instance.list_events(id, limit=limit, page=page, order=order, types=types)
        print("The response of SessionsApi->list_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->list_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **limit** | **int**|  | [optional] [default to 20]
 **page** | **str**|  | [optional] 
 **order** | **str**|  | [optional] [default to &#39;asc&#39;]
 **types** | [**List[str]**](str.md)|  | [optional] 

### Return type

[**ResponseEventList**](ResponseEventList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询会话事件 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**410** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_session_resources**
> ResponseSessionResourceList list_session_resources(id, limit=limit, page=page)

查询 Session 挂载资源

GET /v1/sessions/:id/resources：列出 Session 挂载的文件。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_session_resource_list import ResponseSessionResourceList
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 
    limit = 20 # int |  (optional) (default to 20)
    page = 'page_example' # str |  (optional)

    try:
        # 查询 Session 挂载资源
        api_response = api_instance.list_session_resources(id, limit=limit, page=page)
        print("The response of SessionsApi->list_session_resources:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->list_session_resources: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **limit** | **int**|  | [optional] [default to 20]
 **page** | **str**|  | [optional] 

### Return type

[**ResponseSessionResourceList**](ResponseSessionResourceList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Session 挂载资源 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**410** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_session_tasks**
> ResponseTaskList list_session_tasks(id, limit=limit, page=page, state=state)

查询 Session 后台任务

GET /v1/sessions/:id/tasks：列出 Agent 在 Session 中执行的命令任务。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_task_list import ResponseTaskList
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 
    limit = 20 # int |  (optional) (default to 20)
    page = 'page_example' # str |  (optional)
    state = 'state_example' # str |  (optional)

    try:
        # 查询 Session 后台任务
        api_response = api_instance.list_session_tasks(id, limit=limit, page=page, state=state)
        print("The response of SessionsApi->list_session_tasks:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->list_session_tasks: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **limit** | **int**|  | [optional] [default to 20]
 **page** | **str**|  | [optional] 
 **state** | **str**|  | [optional] 

### Return type

[**ResponseTaskList**](ResponseTaskList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Session 后台任务 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**410** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_sessions**
> ResponseSessionList list_sessions(limit=limit, page=page, offset=offset, agent_id=agent_id, archived=archived, environment_id=environment_id, q=q, order=order, status=status)

查询 Session 列表

GET /v1/sessions：按创建时间倒序列出 Session。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_session_list import ResponseSessionList
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    limit = 20 # int |  (optional) (default to 20)
    page = 'page_example' # str |  (optional)
    offset = 56 # int |  (optional)
    agent_id = 'agent_id_example' # str |  (optional)
    archived = 'false' # str |  (optional) (default to 'false')
    environment_id = 'environment_id_example' # str |  (optional)
    q = 'q_example' # str |  (optional)
    order = 'desc' # str |  (optional) (default to 'desc')
    status = ['status_example'] # List[str] |  (optional)

    try:
        # 查询 Session 列表
        api_response = api_instance.list_sessions(limit=limit, page=page, offset=offset, agent_id=agent_id, archived=archived, environment_id=environment_id, q=q, order=order, status=status)
        print("The response of SessionsApi->list_sessions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->list_sessions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**|  | [optional] [default to 20]
 **page** | **str**|  | [optional] 
 **offset** | **int**|  | [optional] 
 **agent_id** | **str**|  | [optional] 
 **archived** | **str**|  | [optional] [default to &#39;false&#39;]
 **environment_id** | **str**|  | [optional] 
 **q** | **str**|  | [optional] 
 **order** | **str**|  | [optional] [default to &#39;desc&#39;]
 **status** | [**List[str]**](str.md)|  | [optional] 

### Return type

[**ResponseSessionList**](ResponseSessionList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Session 列表 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **send_event**
> ResponseEventSend send_event(id, request_event_submit, idempotency_key=idempotency_key)

发送会话事件

POST /v1/sessions/:id/events：发送消息、回填工具结果、确认、中断或归档。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_event_submit import RequestEventSubmit
from ucloud_managed_agents.models.response_event_send import ResponseEventSend
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 
    request_event_submit = ucloud_managed_agents.RequestEventSubmit() # RequestEventSubmit | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 发送会话事件
        api_response = api_instance.send_event(id, request_event_submit, idempotency_key=idempotency_key)
        print("The response of SessionsApi->send_event:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->send_event: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **request_event_submit** | [**RequestEventSubmit**](RequestEventSubmit.md)|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseEventSend**](ResponseEventSend.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 发送会话事件 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**409** | Managed Agents API 错误 |  -  |
**410** | Managed Agents API 错误 |  -  |
**429** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **session_observability**
> ResponseSessionObservability session_observability(id)

获取会话观测数据

返回会话的只读观测投影，包括用量、工具和时间信息。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_session_observability import ResponseSessionObservability
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 

    try:
        # 获取会话观测数据
        api_response = api_instance.session_observability(id)
        print("The response of SessionsApi->session_observability:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->session_observability: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**ResponseSessionObservability**](ResponseSessionObservability.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 获取会话观测数据 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **session_trace_links**
> ResponseTraceLinks session_trace_links(id)

获取会话 Trace 链接

返回该会话各轮次的 Trace 导出状态及链接。链接可见性取决于部署配置。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_trace_links import ResponseTraceLinks
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 

    try:
        # 获取会话 Trace 链接
        api_response = api_instance.session_trace_links(id)
        print("The response of SessionsApi->session_trace_links:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->session_trace_links: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**ResponseTraceLinks**](ResponseTraceLinks.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 获取会话 Trace 链接 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **stream_events**
> EventStream stream_events(id, event_deltas=event_deltas)

流式获取会话事件

GET /v1/sessions/:id/events/stream：用 SSE 订阅建连之后的事件。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://console.amanager.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = ucloud_managed_agents.Configuration(
    host = "https://console.amanager.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKey
configuration.api_key['ApiKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKey'] = 'Bearer'

# Enter a context with an instance of the API client
with ucloud_managed_agents.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ucloud_managed_agents.SessionsApi(api_client)
    id = 'id_example' # str | 
    event_deltas = 'event_deltas_example' # str |  (optional)

    try:
        # 流式获取会话事件
        api_response = api_instance.stream_events(id, event_deltas=event_deltas)
        print("The response of SessionsApi->stream_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SessionsApi->stream_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **event_deltas** | **str**|  | [optional] 

### Return type

**EventStream**

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/event-stream, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 流式获取会话事件 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**503** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


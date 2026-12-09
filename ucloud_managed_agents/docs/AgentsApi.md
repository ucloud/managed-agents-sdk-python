# ucloud_managed_agents.AgentsApi

All URIs are relative to *https://console.amanager.cn*

Method | HTTP request | Description
------------- | ------------- | -------------
[**archive_agent**](AgentsApi.md#archive_agent) | **POST** /v1/agents/{id}/archive | 归档 Agent
[**create_agent**](AgentsApi.md#create_agent) | **POST** /v1/agents | 创建 Agent
[**delete_agent**](AgentsApi.md#delete_agent) | **DELETE** /v1/agents/{id} | 删除 Agent
[**get_agent**](AgentsApi.md#get_agent) | **GET** /v1/agents/{id} | 查询 Agent 详情
[**list_agent_versions**](AgentsApi.md#list_agent_versions) | **GET** /v1/agents/{id}/versions | 查询 Agent 版本列表
[**list_agents**](AgentsApi.md#list_agents) | **GET** /v1/agents | 查询 Agent 列表
[**update_agent**](AgentsApi.md#update_agent) | **POST** /v1/agents/{id} | 更新 Agent


# **archive_agent**
> ResponseAgent archive_agent(id, idempotency_key=idempotency_key)

归档 Agent

POST /v1/agents/:id/archive：归档 Agent。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_agent import ResponseAgent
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
    api_instance = ucloud_managed_agents.AgentsApi(api_client)
    id = 'id_example' # str | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 归档 Agent
        api_response = api_instance.archive_agent(id, idempotency_key=idempotency_key)
        print("The response of AgentsApi->archive_agent:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentsApi->archive_agent: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseAgent**](ResponseAgent.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 归档 Agent |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**409** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_agent**
> ResponseAgent create_agent(request_agent_create, idempotency_key=idempotency_key)

创建 Agent

POST /v1/agents：创建 Agent 的第 1 个版本。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_agent_create import RequestAgentCreate
from ucloud_managed_agents.models.response_agent import ResponseAgent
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
    api_instance = ucloud_managed_agents.AgentsApi(api_client)
    request_agent_create = ucloud_managed_agents.RequestAgentCreate() # RequestAgentCreate | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 创建 Agent
        api_response = api_instance.create_agent(request_agent_create, idempotency_key=idempotency_key)
        print("The response of AgentsApi->create_agent:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentsApi->create_agent: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_agent_create** | [**RequestAgentCreate**](RequestAgentCreate.md)|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseAgent**](ResponseAgent.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 创建 Agent |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**409** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_agent**
> ResponseAgentDeleted delete_agent(id, idempotency_key=idempotency_key)

删除 Agent

DELETE /v1/agents/:id：删除 Agent。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_agent_deleted import ResponseAgentDeleted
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
    api_instance = ucloud_managed_agents.AgentsApi(api_client)
    id = 'id_example' # str | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 删除 Agent
        api_response = api_instance.delete_agent(id, idempotency_key=idempotency_key)
        print("The response of AgentsApi->delete_agent:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentsApi->delete_agent: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseAgentDeleted**](ResponseAgentDeleted.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 删除 Agent |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**409** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_agent**
> ResponseAgent get_agent(id, version=version)

查询 Agent 详情

GET /v1/agents/:id：读取 Agent 的最新版本或指定版本。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_agent import ResponseAgent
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
    api_instance = ucloud_managed_agents.AgentsApi(api_client)
    id = 'id_example' # str | 
    version = 56 # int |  (optional)

    try:
        # 查询 Agent 详情
        api_response = api_instance.get_agent(id, version=version)
        print("The response of AgentsApi->get_agent:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentsApi->get_agent: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **version** | **int**|  | [optional] 

### Return type

[**ResponseAgent**](ResponseAgent.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Agent 详情 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_agent_versions**
> ResponseAgentVersionList list_agent_versions(id, limit=limit, page=page)

查询 Agent 版本列表

GET /v1/agents/:id/versions：按版本号升序列出全部版本。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_agent_version_list import ResponseAgentVersionList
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
    api_instance = ucloud_managed_agents.AgentsApi(api_client)
    id = 'id_example' # str | 
    limit = 20 # int |  (optional) (default to 20)
    page = 'page_example' # str |  (optional)

    try:
        # 查询 Agent 版本列表
        api_response = api_instance.list_agent_versions(id, limit=limit, page=page)
        print("The response of AgentsApi->list_agent_versions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentsApi->list_agent_versions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **limit** | **int**|  | [optional] [default to 20]
 **page** | **str**|  | [optional] 

### Return type

[**ResponseAgentVersionList**](ResponseAgentVersionList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Agent 版本列表 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_agents**
> ResponseAgentList list_agents(limit=limit, page=page, offset=offset, q=q, order=order, archived=archived)

查询 Agent 列表

GET /v1/agents：按创建时间倒序列出 Agent 的最新版本。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_agent_list import ResponseAgentList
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
    api_instance = ucloud_managed_agents.AgentsApi(api_client)
    limit = 20 # int |  (optional) (default to 20)
    page = 'page_example' # str |  (optional)
    offset = 56 # int |  (optional)
    q = 'q_example' # str |  (optional)
    order = 'desc' # str |  (optional) (default to 'desc')
    archived = 'false' # str |  (optional) (default to 'false')

    try:
        # 查询 Agent 列表
        api_response = api_instance.list_agents(limit=limit, page=page, offset=offset, q=q, order=order, archived=archived)
        print("The response of AgentsApi->list_agents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentsApi->list_agents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**|  | [optional] [default to 20]
 **page** | **str**|  | [optional] 
 **offset** | **int**|  | [optional] 
 **q** | **str**|  | [optional] 
 **order** | **str**|  | [optional] [default to &#39;desc&#39;]
 **archived** | **str**|  | [optional] [default to &#39;false&#39;]

### Return type

[**ResponseAgentList**](ResponseAgentList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Agent 列表 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_agent**
> ResponseAgent update_agent(id, request_agent_update, idempotency_key=idempotency_key)

更新 Agent

POST /v1/agents/:id：修改配置并生成新版本。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_agent_update import RequestAgentUpdate
from ucloud_managed_agents.models.response_agent import ResponseAgent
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
    api_instance = ucloud_managed_agents.AgentsApi(api_client)
    id = 'id_example' # str | 
    request_agent_update = ucloud_managed_agents.RequestAgentUpdate() # RequestAgentUpdate | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 更新 Agent
        api_response = api_instance.update_agent(id, request_agent_update, idempotency_key=idempotency_key)
        print("The response of AgentsApi->update_agent:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentsApi->update_agent: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **request_agent_update** | [**RequestAgentUpdate**](RequestAgentUpdate.md)|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseAgent**](ResponseAgent.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 更新 Agent |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**409** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


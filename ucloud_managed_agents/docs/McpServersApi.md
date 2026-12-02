# ucloud_managed_agents.McpServersApi

All URIs are relative to *https://console.amanager.cn*

Method | HTTP request | Description
------------- | ------------- | -------------
[**list_mcp_servers**](McpServersApi.md#list_mcp_servers) | **GET** /v1/mcp_servers | 查询 MCP 服务目录


# **list_mcp_servers**
> ResponseMcpServerList list_mcp_servers()

查询 MCP 服务目录

GET /v1/mcp_servers：列出本项目可引用的 MCP 服务。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_mcp_server_list import ResponseMcpServerList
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
    api_instance = ucloud_managed_agents.McpServersApi(api_client)

    try:
        # 查询 MCP 服务目录
        api_response = api_instance.list_mcp_servers()
        print("The response of McpServersApi->list_mcp_servers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling McpServersApi->list_mcp_servers: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ResponseMcpServerList**](ResponseMcpServerList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 MCP 服务目录 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


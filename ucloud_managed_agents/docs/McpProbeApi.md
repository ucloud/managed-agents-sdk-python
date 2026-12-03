# ucloud_managed_agents.McpProbeApi

All URIs are relative to *https://console.amanager.cn*

Method | HTTP request | Description
------------- | ------------- | -------------
[**probe_mcp**](McpProbeApi.md#probe_mcp) | **POST** /v1/mcp_probe | 探测 MCP 服务


# **probe_mcp**
> ResponseMcpProbe probe_mcp(request_mcp_user_probe)

探测 MCP 服务

POST /v1/mcp_probe：连接候选 MCP 服务并列出工具。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_mcp_user_probe import RequestMcpUserProbe
from ucloud_managed_agents.models.response_mcp_probe import ResponseMcpProbe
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
    api_instance = ucloud_managed_agents.McpProbeApi(api_client)
    request_mcp_user_probe = ucloud_managed_agents.RequestMcpUserProbe() # RequestMcpUserProbe | 

    try:
        # 探测 MCP 服务
        api_response = api_instance.probe_mcp(request_mcp_user_probe)
        print("The response of McpProbeApi->probe_mcp:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling McpProbeApi->probe_mcp: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_mcp_user_probe** | [**RequestMcpUserProbe**](RequestMcpUserProbe.md)|  | 

### Return type

[**ResponseMcpProbe**](ResponseMcpProbe.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 探测 MCP 服务 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**429** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


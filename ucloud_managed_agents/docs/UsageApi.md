# ucloud_managed_agents.UsageApi

All URIs are relative to *https://console.amanager.cn*

Method | HTTP request | Description
------------- | ------------- | -------------
[**export_usage**](UsageApi.md#export_usage) | **GET** /v1/usage/export | 导出用量明细
[**get_usage**](UsageApi.md#get_usage) | **GET** /v1/usage | 查询用量统计


# **export_usage**
> str export_usage(var_from=var_from, to=to, interval=interval, group_by=group_by, scope=scope)

导出用量明细

GET /v1/usage/export：把用量统计导出为 CSV，每个时间段的每个分组一行。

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
    api_instance = ucloud_managed_agents.UsageApi(api_client)
    var_from = '2013-10-20T19:20:30+01:00' # datetime |  (optional)
    to = '2013-10-20T19:20:30+01:00' # datetime |  (optional)
    interval = 'day' # str |  (optional) (default to 'day')
    group_by = 'none' # str |  (optional) (default to 'none')
    scope = 'self' # str |  (optional) (default to 'self')

    try:
        # 导出用量明细
        api_response = api_instance.export_usage(var_from=var_from, to=to, interval=interval, group_by=group_by, scope=scope)
        print("The response of UsageApi->export_usage:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsageApi->export_usage: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **var_from** | **datetime**|  | [optional] 
 **to** | **datetime**|  | [optional] 
 **interval** | **str**|  | [optional] [default to &#39;day&#39;]
 **group_by** | **str**|  | [optional] [default to &#39;none&#39;]
 **scope** | **str**|  | [optional] [default to &#39;self&#39;]

### Return type

**str**

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/csv, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 导出用量明细 |  * request-id -  <br>  * content-disposition -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_usage**
> ResponseUsage get_usage(var_from=var_from, to=to, interval=interval, group_by=group_by, scope=scope)

查询用量统计

GET /v1/usage：按天或小时统计模型 Token、沙箱运行时长、Session 与轮次，可按模型、Agent、Key 或成员分组。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_usage import ResponseUsage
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
    api_instance = ucloud_managed_agents.UsageApi(api_client)
    var_from = '2013-10-20T19:20:30+01:00' # datetime |  (optional)
    to = '2013-10-20T19:20:30+01:00' # datetime |  (optional)
    interval = 'day' # str |  (optional) (default to 'day')
    group_by = 'none' # str |  (optional) (default to 'none')
    scope = 'self' # str |  (optional) (default to 'self')

    try:
        # 查询用量统计
        api_response = api_instance.get_usage(var_from=var_from, to=to, interval=interval, group_by=group_by, scope=scope)
        print("The response of UsageApi->get_usage:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsageApi->get_usage: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **var_from** | **datetime**|  | [optional] 
 **to** | **datetime**|  | [optional] 
 **interval** | **str**|  | [optional] [default to &#39;day&#39;]
 **group_by** | **str**|  | [optional] [default to &#39;none&#39;]
 **scope** | **str**|  | [optional] [default to &#39;self&#39;]

### Return type

[**ResponseUsage**](ResponseUsage.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询用量统计 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


# ucloud_managed_agents.StorageBindingsApi

All URIs are relative to *https://console.amanager.cn*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_storage_binding**](StorageBindingsApi.md#create_storage_binding) | **POST** /v1/storage_bindings | 创建 Storage
[**delete_storage_binding**](StorageBindingsApi.md#delete_storage_binding) | **DELETE** /v1/storage_bindings/{id} | 删除 Storage
[**get_storage_binding**](StorageBindingsApi.md#get_storage_binding) | **GET** /v1/storage_bindings/{id} | 查询 Storage 详情
[**get_storage_binding_references**](StorageBindingsApi.md#get_storage_binding_references) | **GET** /v1/storage_bindings/{id}/references | 查看 Storage 的引用关系
[**list_storage_bindings**](StorageBindingsApi.md#list_storage_bindings) | **GET** /v1/storage_bindings | 查询 Storage 列表
[**list_storage_objects**](StorageBindingsApi.md#list_storage_objects) | **GET** /v1/storage_bindings/{id}/objects | 浏览 Storage 中的对象
[**update_storage_binding_credentials**](StorageBindingsApi.md#update_storage_binding_credentials) | **POST** /v1/storage_bindings/{id}/credentials | 更新 Storage 凭据


# **create_storage_binding**
> ResponseStorageBinding create_storage_binding(request_storage_binding_create, idempotency_key=idempotency_key)

创建 Storage

POST /v1/storage_bindings：绑定项目自己的 US3 Bucket。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_storage_binding_create import RequestStorageBindingCreate
from ucloud_managed_agents.models.response_storage_binding import ResponseStorageBinding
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
    api_instance = ucloud_managed_agents.StorageBindingsApi(api_client)
    request_storage_binding_create = ucloud_managed_agents.RequestStorageBindingCreate() # RequestStorageBindingCreate | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 创建 Storage
        api_response = api_instance.create_storage_binding(request_storage_binding_create, idempotency_key=idempotency_key)
        print("The response of StorageBindingsApi->create_storage_binding:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StorageBindingsApi->create_storage_binding: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_storage_binding_create** | [**RequestStorageBindingCreate**](RequestStorageBindingCreate.md)|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseStorageBinding**](ResponseStorageBinding.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 创建 Storage |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**409** | Managed Agents API 错误 |  -  |
**502** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_storage_binding**
> ResponseStorageBindingDeleted delete_storage_binding(id)

删除 Storage

DELETE /v1/storage_bindings/:id：删除 Storage。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_storage_binding_deleted import ResponseStorageBindingDeleted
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
    api_instance = ucloud_managed_agents.StorageBindingsApi(api_client)
    id = 'id_example' # str | 

    try:
        # 删除 Storage
        api_response = api_instance.delete_storage_binding(id)
        print("The response of StorageBindingsApi->delete_storage_binding:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StorageBindingsApi->delete_storage_binding: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**ResponseStorageBindingDeleted**](ResponseStorageBindingDeleted.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 删除 Storage |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_storage_binding**
> ResponseStorageBinding get_storage_binding(id)

查询 Storage 详情

GET /v1/storage_bindings/:id：读取一个 Storage。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_storage_binding import ResponseStorageBinding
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
    api_instance = ucloud_managed_agents.StorageBindingsApi(api_client)
    id = 'id_example' # str | 

    try:
        # 查询 Storage 详情
        api_response = api_instance.get_storage_binding(id)
        print("The response of StorageBindingsApi->get_storage_binding:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StorageBindingsApi->get_storage_binding: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**ResponseStorageBinding**](ResponseStorageBinding.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Storage 详情 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_storage_binding_references**
> ResponseStorageBindingReferences get_storage_binding_references(id)

查看 Storage 的引用关系

GET /v1/storage_bindings/:id/references：哪些 Environment 导出到这里、哪些 Session 挂载了它。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_storage_binding_references import ResponseStorageBindingReferences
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
    api_instance = ucloud_managed_agents.StorageBindingsApi(api_client)
    id = 'id_example' # str | 

    try:
        # 查看 Storage 的引用关系
        api_response = api_instance.get_storage_binding_references(id)
        print("The response of StorageBindingsApi->get_storage_binding_references:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StorageBindingsApi->get_storage_binding_references: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**ResponseStorageBindingReferences**](ResponseStorageBindingReferences.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查看 Storage 的引用关系 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_storage_bindings**
> ResponseStorageBindingList list_storage_bindings()

查询 Storage 列表

GET /v1/storage_bindings：列出项目的 Storage。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_storage_binding_list import ResponseStorageBindingList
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
    api_instance = ucloud_managed_agents.StorageBindingsApi(api_client)

    try:
        # 查询 Storage 列表
        api_response = api_instance.list_storage_bindings()
        print("The response of StorageBindingsApi->list_storage_bindings:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StorageBindingsApi->list_storage_bindings: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ResponseStorageBindingList**](ResponseStorageBindingList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Storage 列表 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_storage_objects**
> ResponseStorageObjects list_storage_objects(id, prefix=prefix, page=page)

浏览 Storage 中的对象

GET /v1/storage_bindings/:id/objects：逐层浏览 Storage 中的目录和文件。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_storage_objects import ResponseStorageObjects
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
    api_instance = ucloud_managed_agents.StorageBindingsApi(api_client)
    id = 'id_example' # str | 
    prefix = 'prefix_example' # str |  (optional)
    page = 'page_example' # str |  (optional)

    try:
        # 浏览 Storage 中的对象
        api_response = api_instance.list_storage_objects(id, prefix=prefix, page=page)
        print("The response of StorageBindingsApi->list_storage_objects:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StorageBindingsApi->list_storage_objects: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **prefix** | **str**|  | [optional] 
 **page** | **str**|  | [optional] 

### Return type

[**ResponseStorageObjects**](ResponseStorageObjects.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 浏览 Storage 中的对象 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**502** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_storage_binding_credentials**
> ResponseStorageBinding update_storage_binding_credentials(id, request_storage_binding_credentials, idempotency_key=idempotency_key)

更新 Storage 凭据

POST /v1/storage_bindings/:id/credentials：换一把 US3 令牌，重新探测权限。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_storage_binding_credentials import RequestStorageBindingCredentials
from ucloud_managed_agents.models.response_storage_binding import ResponseStorageBinding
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
    api_instance = ucloud_managed_agents.StorageBindingsApi(api_client)
    id = 'id_example' # str | 
    request_storage_binding_credentials = ucloud_managed_agents.RequestStorageBindingCredentials() # RequestStorageBindingCredentials | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 更新 Storage 凭据
        api_response = api_instance.update_storage_binding_credentials(id, request_storage_binding_credentials, idempotency_key=idempotency_key)
        print("The response of StorageBindingsApi->update_storage_binding_credentials:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StorageBindingsApi->update_storage_binding_credentials: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **request_storage_binding_credentials** | [**RequestStorageBindingCredentials**](RequestStorageBindingCredentials.md)|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseStorageBinding**](ResponseStorageBinding.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 更新 Storage 凭据 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**502** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


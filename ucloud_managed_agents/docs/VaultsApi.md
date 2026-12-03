# ucloud_managed_agents.VaultsApi

All URIs are relative to *https://console.amanager.cn*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_credential**](VaultsApi.md#create_credential) | **POST** /v1/vaults/{id}/credentials | 创建凭据
[**create_vault**](VaultsApi.md#create_vault) | **POST** /v1/vaults | 创建保管库
[**delete_credential**](VaultsApi.md#delete_credential) | **DELETE** /v1/vaults/{id}/credentials/{cid} | 撤销凭据
[**delete_vault**](VaultsApi.md#delete_vault) | **DELETE** /v1/vaults/{id} | 删除保管库
[**get_vault**](VaultsApi.md#get_vault) | **GET** /v1/vaults/{id} | 查询保管库详情
[**list_credentials**](VaultsApi.md#list_credentials) | **GET** /v1/vaults/{id}/credentials | 查询凭据列表
[**list_vaults**](VaultsApi.md#list_vaults) | **GET** /v1/vaults | 查询保管库列表
[**update_credential**](VaultsApi.md#update_credential) | **POST** /v1/vaults/{id}/credentials/{cid} | 更新凭据


# **create_credential**
> ResponseCredential create_credential(id, request_credential_create, idempotency_key=idempotency_key)

创建凭据

POST /v1/vaults/:id/credentials：为一个 MCP 服务地址保存凭据。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_credential_create import RequestCredentialCreate
from ucloud_managed_agents.models.response_credential import ResponseCredential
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
    api_instance = ucloud_managed_agents.VaultsApi(api_client)
    id = 'id_example' # str | 
    request_credential_create = ucloud_managed_agents.RequestCredentialCreate() # RequestCredentialCreate | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 创建凭据
        api_response = api_instance.create_credential(id, request_credential_create, idempotency_key=idempotency_key)
        print("The response of VaultsApi->create_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VaultsApi->create_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **request_credential_create** | [**RequestCredentialCreate**](RequestCredentialCreate.md)|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseCredential**](ResponseCredential.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 创建凭据 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**409** | Managed Agents API 错误 |  -  |
**429** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_vault**
> ResponseVault create_vault(request_vault_create, idempotency_key=idempotency_key)

创建保管库

POST /v1/vaults：创建一个保管库。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_vault_create import RequestVaultCreate
from ucloud_managed_agents.models.response_vault import ResponseVault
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
    api_instance = ucloud_managed_agents.VaultsApi(api_client)
    request_vault_create = ucloud_managed_agents.RequestVaultCreate() # RequestVaultCreate | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 创建保管库
        api_response = api_instance.create_vault(request_vault_create, idempotency_key=idempotency_key)
        print("The response of VaultsApi->create_vault:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VaultsApi->create_vault: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_vault_create** | [**RequestVaultCreate**](RequestVaultCreate.md)|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseVault**](ResponseVault.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 创建保管库 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**429** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_credential**
> ResponseCredential delete_credential(id, cid, idempotency_key=idempotency_key)

撤销凭据

DELETE /v1/vaults/:id/credentials/:cid：撤销一条凭据。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_credential import ResponseCredential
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
    api_instance = ucloud_managed_agents.VaultsApi(api_client)
    id = 'id_example' # str | 
    cid = 'cid_example' # str | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 撤销凭据
        api_response = api_instance.delete_credential(id, cid, idempotency_key=idempotency_key)
        print("The response of VaultsApi->delete_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VaultsApi->delete_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **cid** | **str**|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseCredential**](ResponseCredential.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 撤销凭据 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_vault**
> ResponseVaultDeleted delete_vault(id, idempotency_key=idempotency_key)

删除保管库

DELETE /v1/vaults/:id：删除保管库并撤销其中全部凭据。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_vault_deleted import ResponseVaultDeleted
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
    api_instance = ucloud_managed_agents.VaultsApi(api_client)
    id = 'id_example' # str | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 删除保管库
        api_response = api_instance.delete_vault(id, idempotency_key=idempotency_key)
        print("The response of VaultsApi->delete_vault:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VaultsApi->delete_vault: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseVaultDeleted**](ResponseVaultDeleted.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 删除保管库 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_vault**
> ResponseVault get_vault(id)

查询保管库详情

GET /v1/vaults/:id：读取一个保管库。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_vault import ResponseVault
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
    api_instance = ucloud_managed_agents.VaultsApi(api_client)
    id = 'id_example' # str | 

    try:
        # 查询保管库详情
        api_response = api_instance.get_vault(id)
        print("The response of VaultsApi->get_vault:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VaultsApi->get_vault: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**ResponseVault**](ResponseVault.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询保管库详情 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_credentials**
> ResponseCredentialList list_credentials(id)

查询凭据列表

GET /v1/vaults/:id/credentials：列出保管库中的凭据。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_credential_list import ResponseCredentialList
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
    api_instance = ucloud_managed_agents.VaultsApi(api_client)
    id = 'id_example' # str | 

    try:
        # 查询凭据列表
        api_response = api_instance.list_credentials(id)
        print("The response of VaultsApi->list_credentials:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VaultsApi->list_credentials: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**ResponseCredentialList**](ResponseCredentialList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询凭据列表 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_vaults**
> ResponseVaultList list_vaults()

查询保管库列表

GET /v1/vaults：列出你的保管库。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_vault_list import ResponseVaultList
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
    api_instance = ucloud_managed_agents.VaultsApi(api_client)

    try:
        # 查询保管库列表
        api_response = api_instance.list_vaults()
        print("The response of VaultsApi->list_vaults:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VaultsApi->list_vaults: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ResponseVaultList**](ResponseVaultList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询保管库列表 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_credential**
> ResponseCredential update_credential(id, cid, request_credential_update, idempotency_key=idempotency_key)

更新凭据

POST /v1/vaults/:id/credentials/:cid：改名或轮换 token。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_credential_update import RequestCredentialUpdate
from ucloud_managed_agents.models.response_credential import ResponseCredential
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
    api_instance = ucloud_managed_agents.VaultsApi(api_client)
    id = 'id_example' # str | 
    cid = 'cid_example' # str | 
    request_credential_update = ucloud_managed_agents.RequestCredentialUpdate() # RequestCredentialUpdate | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 更新凭据
        api_response = api_instance.update_credential(id, cid, request_credential_update, idempotency_key=idempotency_key)
        print("The response of VaultsApi->update_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VaultsApi->update_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **cid** | **str**|  | 
 **request_credential_update** | [**RequestCredentialUpdate**](RequestCredentialUpdate.md)|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseCredential**](ResponseCredential.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 更新凭据 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**409** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


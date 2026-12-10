# ucloud_managed_agents.SkillsApi

All URIs are relative to *https://console.amanager.cn*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_skill**](SkillsApi.md#create_skill) | **POST** /v1/skills | 上传 Skill
[**create_skill_version**](SkillsApi.md#create_skill_version) | **POST** /v1/skills/{id}/versions | 创建 Skill 新版本
[**delete_skill**](SkillsApi.md#delete_skill) | **DELETE** /v1/skills/{id} | 删除 Skill
[**download_skill_version**](SkillsApi.md#download_skill_version) | **GET** /v1/skills/{id}/versions/{version}/content | 下载指定版本的 Skill
[**get_skill**](SkillsApi.md#get_skill) | **GET** /v1/skills/{id} | 查询 Skill 详情
[**get_skill_version**](SkillsApi.md#get_skill_version) | **GET** /v1/skills/{id}/versions/{version} | 查询指定版本的 Skill
[**import_github_skills**](SkillsApi.md#import_github_skills) | **POST** /v1/skills/github/import | 导入 GitHub Skill
[**list_skill_agents**](SkillsApi.md#list_skill_agents) | **GET** /v1/skills/{id}/agents | 查询使用 Skill 的 Agent
[**list_skill_versions**](SkillsApi.md#list_skill_versions) | **GET** /v1/skills/{id}/versions | 查询 Skill 版本列表
[**list_skills**](SkillsApi.md#list_skills) | **GET** /v1/skills | 查询 Skill 列表
[**rollback_skill**](SkillsApi.md#rollback_skill) | **POST** /v1/skills/{id}/rollback | 回滚 Skill
[**scan_github_skills**](SkillsApi.md#scan_github_skills) | **POST** /v1/skills/github/scan | 扫描 GitHub Skill
[**update_skill**](SkillsApi.md#update_skill) | **POST** /v1/skills/{id} | 更新 Skill 设置


# **create_skill**
> ResponseSkillWrite create_skill(file, idempotency_key=idempotency_key, display_title=display_title, protection_enabled=protection_enabled)

上传 Skill

POST /v1/skills：上传 ZIP 或 SKILL.md 创建 Skill。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_skill_write import ResponseSkillWrite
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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    file = None # bytes | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)
    display_title = 'display_title_example' # str |  (optional)
    protection_enabled = 'protection_enabled_example' # str |  (optional)

    try:
        # 上传 Skill
        api_response = api_instance.create_skill(file, idempotency_key=idempotency_key, display_title=display_title, protection_enabled=protection_enabled)
        print("The response of SkillsApi->create_skill:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->create_skill: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file** | **bytes**|  | 
 **idempotency_key** | **str**|  | [optional] 
 **display_title** | **str**|  | [optional] 
 **protection_enabled** | **str**|  | [optional] 

### Return type

[**ResponseSkillWrite**](ResponseSkillWrite.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 上传 Skill |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**409** | Managed Agents API 错误 |  -  |
**413** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_skill_version**
> ResponseSkillWrite create_skill_version(id, file, idempotency_key=idempotency_key, display_title=display_title, protection_enabled=protection_enabled)

创建 Skill 新版本

POST /v1/skills/:id/versions：上传新内容生成新版本。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_skill_write import ResponseSkillWrite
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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    id = 'id_example' # str | 
    file = None # bytes | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)
    display_title = 'display_title_example' # str |  (optional)
    protection_enabled = 'protection_enabled_example' # str |  (optional)

    try:
        # 创建 Skill 新版本
        api_response = api_instance.create_skill_version(id, file, idempotency_key=idempotency_key, display_title=display_title, protection_enabled=protection_enabled)
        print("The response of SkillsApi->create_skill_version:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->create_skill_version: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **file** | **bytes**|  | 
 **idempotency_key** | **str**|  | [optional] 
 **display_title** | **str**|  | [optional] 
 **protection_enabled** | **str**|  | [optional] 

### Return type

[**ResponseSkillWrite**](ResponseSkillWrite.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 创建 Skill 新版本 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**413** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_skill**
> ResponseSkillDeleted delete_skill(id, idempotency_key=idempotency_key)

删除 Skill

DELETE /v1/skills/:id：删除自定义 Skill。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_skill_deleted import ResponseSkillDeleted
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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    id = 'id_example' # str | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 删除 Skill
        api_response = api_instance.delete_skill(id, idempotency_key=idempotency_key)
        print("The response of SkillsApi->delete_skill:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->delete_skill: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseSkillDeleted**](ResponseSkillDeleted.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 删除 Skill |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **download_skill_version**
> bytes download_skill_version(id, version)

下载指定版本的 Skill

GET /v1/skills/:id/versions/:version/content：下载版本 ZIP。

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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    id = 'id_example' # str | 
    version = 'version_example' # str | 

    try:
        # 下载指定版本的 Skill
        api_response = api_instance.download_skill_version(id, version)
        print("The response of SkillsApi->download_skill_version:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->download_skill_version: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **version** | **str**|  | 

### Return type

**bytes**

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/zip, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 下载指定版本的 Skill |  * request-id -  <br>  * content-disposition -  <br>  * x-content-sha256 -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_skill**
> ResponseSkillDetail get_skill(id)

查询 Skill 详情

GET /v1/skills/:id：读取 Skill 及其发布记录。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_skill_detail import ResponseSkillDetail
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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    id = 'id_example' # str | 

    try:
        # 查询 Skill 详情
        api_response = api_instance.get_skill(id)
        print("The response of SkillsApi->get_skill:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->get_skill: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**ResponseSkillDetail**](ResponseSkillDetail.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Skill 详情 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_skill_version**
> ResponseSkillVersionContent get_skill_version(id, version)

查询指定版本的 Skill

GET /v1/skills/:id/versions/:version：读取一个版本的文件内容。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_skill_version_content import ResponseSkillVersionContent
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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    id = 'id_example' # str | 
    version = 'version_example' # str | 

    try:
        # 查询指定版本的 Skill
        api_response = api_instance.get_skill_version(id, version)
        print("The response of SkillsApi->get_skill_version:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->get_skill_version: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **version** | **str**|  | 

### Return type

[**ResponseSkillVersionContent**](ResponseSkillVersionContent.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询指定版本的 Skill |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **import_github_skills**
> ResponseGithubImport import_github_skills(request_import_github_skills_api, idempotency_key=idempotency_key)

导入 GitHub Skill

POST /v1/skills/github/import：按扫描结果导入选中的 Skill。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_import_github_skills_api import RequestImportGithubSkillsApi
from ucloud_managed_agents.models.response_github_import import ResponseGithubImport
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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    request_import_github_skills_api = ucloud_managed_agents.RequestImportGithubSkillsApi() # RequestImportGithubSkillsApi | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 导入 GitHub Skill
        api_response = api_instance.import_github_skills(request_import_github_skills_api, idempotency_key=idempotency_key)
        print("The response of SkillsApi->import_github_skills:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->import_github_skills: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_import_github_skills_api** | [**RequestImportGithubSkillsApi**](RequestImportGithubSkillsApi.md)|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseGithubImport**](ResponseGithubImport.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 导入 GitHub Skill |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**413** | Managed Agents API 错误 |  -  |
**503** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_skill_agents**
> ResponseSkillAgentList list_skill_agents(id)

查询使用 Skill 的 Agent

GET /v1/skills/:id/agents：列出最新版本绑定此 Skill 的 Agent，以及它们是否仍固定在旧版本。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_skill_agent_list import ResponseSkillAgentList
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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    id = 'id_example' # str | 

    try:
        # 查询使用 Skill 的 Agent
        api_response = api_instance.list_skill_agents(id)
        print("The response of SkillsApi->list_skill_agents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->list_skill_agents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 

### Return type

[**ResponseSkillAgentList**](ResponseSkillAgentList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询使用 Skill 的 Agent |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_skill_versions**
> ResponseSkillVersionList list_skill_versions(id, limit=limit, page=page)

查询 Skill 版本列表

GET /v1/skills/:id/versions：按发布顺序倒序列出版本。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_skill_version_list import ResponseSkillVersionList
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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    id = 'id_example' # str | 
    limit = 20 # int |  (optional) (default to 20)
    page = 'page_example' # str |  (optional)

    try:
        # 查询 Skill 版本列表
        api_response = api_instance.list_skill_versions(id, limit=limit, page=page)
        print("The response of SkillsApi->list_skill_versions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->list_skill_versions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **limit** | **int**|  | [optional] [default to 20]
 **page** | **str**|  | [optional] 

### Return type

[**ResponseSkillVersionList**](ResponseSkillVersionList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Skill 版本列表 |  * request-id -  <br>  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_skills**
> ResponseSkillList list_skills(limit=limit, page=page, source=source, offset=offset, q=q, order=order)

查询 Skill 列表

GET /v1/skills：列出项目的自定义 Skill 或平台预置 Skill。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_skill_list import ResponseSkillList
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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    limit = 20 # int |  (optional) (default to 20)
    page = 'page_example' # str |  (optional)
    source = 'custom' # str |  (optional) (default to 'custom')
    offset = 56 # int |  (optional)
    q = 'q_example' # str |  (optional)
    order = 'order_example' # str |  (optional)

    try:
        # 查询 Skill 列表
        api_response = api_instance.list_skills(limit=limit, page=page, source=source, offset=offset, q=q, order=order)
        print("The response of SkillsApi->list_skills:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->list_skills: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**|  | [optional] [default to 20]
 **page** | **str**|  | [optional] 
 **source** | **str**|  | [optional] [default to &#39;custom&#39;]
 **offset** | **int**|  | [optional] 
 **q** | **str**|  | [optional] 
 **order** | **str**|  | [optional] 

### Return type

[**ResponseSkillList**](ResponseSkillList.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询 Skill 列表 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rollback_skill**
> ResponseSkillRollback rollback_skill(id, request_rollback_skill_api, idempotency_key=idempotency_key)

回滚 Skill

POST /v1/skills/:id/rollback：把历史版本重新设为最新版本。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_rollback_skill_api import RequestRollbackSkillApi
from ucloud_managed_agents.models.response_skill_rollback import ResponseSkillRollback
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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    id = 'id_example' # str | 
    request_rollback_skill_api = ucloud_managed_agents.RequestRollbackSkillApi() # RequestRollbackSkillApi | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)

    try:
        # 回滚 Skill
        api_response = api_instance.rollback_skill(id, request_rollback_skill_api, idempotency_key=idempotency_key)
        print("The response of SkillsApi->rollback_skill:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->rollback_skill: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **request_rollback_skill_api** | [**RequestRollbackSkillApi**](RequestRollbackSkillApi.md)|  | 
 **idempotency_key** | **str**|  | [optional] 

### Return type

[**ResponseSkillRollback**](ResponseSkillRollback.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 回滚 Skill |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **scan_github_skills**
> ResponseGithubScan scan_github_skills(request_scan_github_skills_api)

扫描 GitHub Skill

POST /v1/skills/github/scan：列出公开仓库中的 Skill 候选。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.request_scan_github_skills_api import RequestScanGithubSkillsApi
from ucloud_managed_agents.models.response_github_scan import ResponseGithubScan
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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    request_scan_github_skills_api = ucloud_managed_agents.RequestScanGithubSkillsApi() # RequestScanGithubSkillsApi | 

    try:
        # 扫描 GitHub Skill
        api_response = api_instance.scan_github_skills(request_scan_github_skills_api)
        print("The response of SkillsApi->scan_github_skills:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->scan_github_skills: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_scan_github_skills_api** | [**RequestScanGithubSkillsApi**](RequestScanGithubSkillsApi.md)|  | 

### Return type

[**ResponseGithubScan**](ResponseGithubScan.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 扫描 GitHub Skill |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**413** | Managed Agents API 错误 |  -  |
**503** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_skill**
> ResponseSkillDetail update_skill(id, idempotency_key=idempotency_key, update_skill_request=update_skill_request)

更新 Skill 设置

POST /v1/skills/:id：修改显示名称或内容保护。

### Example

* Api Key Authentication (ApiKey):

```python
import ucloud_managed_agents
from ucloud_managed_agents.models.response_skill_detail import ResponseSkillDetail
from ucloud_managed_agents.models.update_skill_request import UpdateSkillRequest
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
    api_instance = ucloud_managed_agents.SkillsApi(api_client)
    id = 'id_example' # str | 
    idempotency_key = 'idempotency_key_example' # str |  (optional)
    update_skill_request = ucloud_managed_agents.UpdateSkillRequest() # UpdateSkillRequest |  (optional)

    try:
        # 更新 Skill 设置
        api_response = api_instance.update_skill(id, idempotency_key=idempotency_key, update_skill_request=update_skill_request)
        print("The response of SkillsApi->update_skill:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SkillsApi->update_skill: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**|  | 
 **idempotency_key** | **str**|  | [optional] 
 **update_skill_request** | [**UpdateSkillRequest**](UpdateSkillRequest.md)|  | [optional] 

### Return type

[**ResponseSkillDetail**](ResponseSkillDetail.md)

### Authorization

[ApiKey](../README.md#ApiKey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 更新 Skill 设置 |  * request-id -  <br>  |
**400** | Managed Agents API 错误 |  -  |
**401** | Managed Agents API 错误 |  -  |
**403** | Managed Agents API 错误 |  -  |
**404** | Managed Agents API 错误 |  -  |
**0** | 其他 Managed Agents API 错误 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


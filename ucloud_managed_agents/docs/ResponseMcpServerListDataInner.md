# ResponseMcpServerListDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**name** | **str** |  | 
**url** | **str** |  | 
**tools** | [**List[ResponseMcpServerListDataInnerToolsInner]**](ResponseMcpServerListDataInnerToolsInner.md) |  | 
**auth** | **str** |  | 
**credential_status** | **str** |  | 
**created_at** | **str** |  | 
**updated_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_mcp_server_list_data_inner import ResponseMcpServerListDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseMcpServerListDataInner from a JSON string
response_mcp_server_list_data_inner_instance = ResponseMcpServerListDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseMcpServerListDataInner.to_json())

# convert the object into a dict
response_mcp_server_list_data_inner_dict = response_mcp_server_list_data_inner_instance.to_dict()
# create an instance of ResponseMcpServerListDataInner from a dict
response_mcp_server_list_data_inner_from_dict = ResponseMcpServerListDataInner.from_dict(response_mcp_server_list_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



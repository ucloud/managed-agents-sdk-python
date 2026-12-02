# ResponseMcpServerList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseMcpServerListDataInner]**](ResponseMcpServerListDataInner.md) |  | 
**next_page** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_mcp_server_list import ResponseMcpServerList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseMcpServerList from a JSON string
response_mcp_server_list_instance = ResponseMcpServerList.from_json(json)
# print the JSON string representation of the object
print(ResponseMcpServerList.to_json())

# convert the object into a dict
response_mcp_server_list_dict = response_mcp_server_list_instance.to_dict()
# create an instance of ResponseMcpServerList from a dict
response_mcp_server_list_from_dict = ResponseMcpServerList.from_dict(response_mcp_server_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



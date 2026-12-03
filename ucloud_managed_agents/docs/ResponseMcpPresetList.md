# ResponseMcpPresetList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseMcpPresetListDataInner]**](ResponseMcpPresetListDataInner.md) |  | 
**next_page** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_mcp_preset_list import ResponseMcpPresetList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseMcpPresetList from a JSON string
response_mcp_preset_list_instance = ResponseMcpPresetList.from_json(json)
# print the JSON string representation of the object
print(ResponseMcpPresetList.to_json())

# convert the object into a dict
response_mcp_preset_list_dict = response_mcp_preset_list_instance.to_dict()
# create an instance of ResponseMcpPresetList from a dict
response_mcp_preset_list_from_dict = ResponseMcpPresetList.from_dict(response_mcp_preset_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



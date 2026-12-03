# ResponseMcpPresetListDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**name** | **str** |  | 
**url** | **str** |  | 
**description** | **str** |  | 
**documentation_url** | **str** |  | 
**source** | **str** |  | 
**auth** | **str** |  | 
**permission_policy** | **str** |  | 
**tools** | **List[object]** |  | 
**credential_status** | [**None**](None.md) |  | 
**updated_at** | [**None**](None.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_mcp_preset_list_data_inner import ResponseMcpPresetListDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseMcpPresetListDataInner from a JSON string
response_mcp_preset_list_data_inner_instance = ResponseMcpPresetListDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseMcpPresetListDataInner.to_json())

# convert the object into a dict
response_mcp_preset_list_data_inner_dict = response_mcp_preset_list_data_inner_instance.to_dict()
# create an instance of ResponseMcpPresetListDataInner from a dict
response_mcp_preset_list_data_inner_from_dict = ResponseMcpPresetListDataInner.from_dict(response_mcp_preset_list_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



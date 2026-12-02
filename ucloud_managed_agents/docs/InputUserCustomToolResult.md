# InputUserCustomToolResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**custom_tool_use_id** | **str** |  | 
**content** | [**List[TextContent]**](TextContent.md) |  | 
**is_error** | **bool** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.input_user_custom_tool_result import InputUserCustomToolResult

# TODO update the JSON string below
json = "{}"
# create an instance of InputUserCustomToolResult from a JSON string
input_user_custom_tool_result_instance = InputUserCustomToolResult.from_json(json)
# print the JSON string representation of the object
print(InputUserCustomToolResult.to_json())

# convert the object into a dict
input_user_custom_tool_result_dict = input_user_custom_tool_result_instance.to_dict()
# create an instance of InputUserCustomToolResult from a dict
input_user_custom_tool_result_from_dict = InputUserCustomToolResult.from_dict(input_user_custom_tool_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



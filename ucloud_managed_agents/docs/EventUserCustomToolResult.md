# EventUserCustomToolResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 
**custom_tool_use_id** | **str** |  | 
**content** | [**List[EventUserMessageContentInner]**](EventUserMessageContentInner.md) |  | 
**is_error** | **bool** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.event_user_custom_tool_result import EventUserCustomToolResult

# TODO update the JSON string below
json = "{}"
# create an instance of EventUserCustomToolResult from a JSON string
event_user_custom_tool_result_instance = EventUserCustomToolResult.from_json(json)
# print the JSON string representation of the object
print(EventUserCustomToolResult.to_json())

# convert the object into a dict
event_user_custom_tool_result_dict = event_user_custom_tool_result_instance.to_dict()
# create an instance of EventUserCustomToolResult from a dict
event_user_custom_tool_result_from_dict = EventUserCustomToolResult.from_dict(event_user_custom_tool_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# EventAgentCustomToolUse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 
**name** | **str** |  | 
**input** | **Dict[str, Optional[object]]** |  | 

## Example

```python
from ucloud_managed_agents.models.event_agent_custom_tool_use import EventAgentCustomToolUse

# TODO update the JSON string below
json = "{}"
# create an instance of EventAgentCustomToolUse from a JSON string
event_agent_custom_tool_use_instance = EventAgentCustomToolUse.from_json(json)
# print the JSON string representation of the object
print(EventAgentCustomToolUse.to_json())

# convert the object into a dict
event_agent_custom_tool_use_dict = event_agent_custom_tool_use_instance.to_dict()
# create an instance of EventAgentCustomToolUse from a dict
event_agent_custom_tool_use_from_dict = EventAgentCustomToolUse.from_dict(event_agent_custom_tool_use_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



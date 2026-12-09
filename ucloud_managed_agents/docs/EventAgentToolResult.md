# EventAgentToolResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 
**tool_use_id** | **str** |  | 
**is_error** | **bool** |  | 
**content** | [**List[EventUserMessageContentInner]**](EventUserMessageContentInner.md) |  | 
**mcp_server_name** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.event_agent_tool_result import EventAgentToolResult

# TODO update the JSON string below
json = "{}"
# create an instance of EventAgentToolResult from a JSON string
event_agent_tool_result_instance = EventAgentToolResult.from_json(json)
# print the JSON string representation of the object
print(EventAgentToolResult.to_json())

# convert the object into a dict
event_agent_tool_result_dict = event_agent_tool_result_instance.to_dict()
# create an instance of EventAgentToolResult from a dict
event_agent_tool_result_from_dict = EventAgentToolResult.from_dict(event_agent_tool_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



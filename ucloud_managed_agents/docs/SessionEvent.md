# SessionEvent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 
**content** | [**List[EventUserMessageContentInner]**](EventUserMessageContentInner.md) |  | 
**custom_tool_use_id** | **str** |  | 
**is_error** | **bool** |  | 
**tool_use_id** | **str** |  | 
**result** | **str** |  | 
**deny_message** | **str** |  | [optional] 
**target_input_event_id** | **str** |  | [optional] 
**name** | **str** |  | 
**input** | **Dict[str, Optional[object]]** |  | 
**evaluated_permission** | **str** |  | 
**mcp_server_name** | **str** |  | [optional] 
**reason** | **str** |  | 
**stop_reason** | [**EventSessionStatusIdleStopReason**](EventSessionStatusIdleStopReason.md) |  | 
**error** | [**EventSessionErrorError**](EventSessionErrorError.md) |  | 
**generation** | **int** |  | 
**state** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.session_event import SessionEvent

# TODO update the JSON string below
json = "{}"
# create an instance of SessionEvent from a JSON string
session_event_instance = SessionEvent.from_json(json)
# print the JSON string representation of the object
print(SessionEvent.to_json())

# convert the object into a dict
session_event_dict = session_event_instance.to_dict()
# create an instance of SessionEvent from a dict
session_event_from_dict = SessionEvent.from_dict(session_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



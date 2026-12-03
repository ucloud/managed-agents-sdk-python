# EventSessionStatusIdle


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 
**stop_reason** | [**EventSessionStatusIdleStopReason**](EventSessionStatusIdleStopReason.md) |  | 

## Example

```python
from ucloud_managed_agents.models.event_session_status_idle import EventSessionStatusIdle

# TODO update the JSON string below
json = "{}"
# create an instance of EventSessionStatusIdle from a JSON string
event_session_status_idle_instance = EventSessionStatusIdle.from_json(json)
# print the JSON string representation of the object
print(EventSessionStatusIdle.to_json())

# convert the object into a dict
event_session_status_idle_dict = event_session_status_idle_instance.to_dict()
# create an instance of EventSessionStatusIdle from a dict
event_session_status_idle_from_dict = EventSessionStatusIdle.from_dict(event_session_status_idle_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



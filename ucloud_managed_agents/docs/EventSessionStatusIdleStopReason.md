# EventSessionStatusIdleStopReason


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**wrap_up_reason** | **str** |  | [optional] 
**event_ids** | **List[str]** |  | 

## Example

```python
from ucloud_managed_agents.models.event_session_status_idle_stop_reason import EventSessionStatusIdleStopReason

# TODO update the JSON string below
json = "{}"
# create an instance of EventSessionStatusIdleStopReason from a JSON string
event_session_status_idle_stop_reason_instance = EventSessionStatusIdleStopReason.from_json(json)
# print the JSON string representation of the object
print(EventSessionStatusIdleStopReason.to_json())

# convert the object into a dict
event_session_status_idle_stop_reason_dict = event_session_status_idle_stop_reason_instance.to_dict()
# create an instance of EventSessionStatusIdleStopReason from a dict
event_session_status_idle_stop_reason_from_dict = EventSessionStatusIdleStopReason.from_dict(event_session_status_idle_stop_reason_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



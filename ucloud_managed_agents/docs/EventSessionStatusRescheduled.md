# EventSessionStatusRescheduled


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.event_session_status_rescheduled import EventSessionStatusRescheduled

# TODO update the JSON string below
json = "{}"
# create an instance of EventSessionStatusRescheduled from a JSON string
event_session_status_rescheduled_instance = EventSessionStatusRescheduled.from_json(json)
# print the JSON string representation of the object
print(EventSessionStatusRescheduled.to_json())

# convert the object into a dict
event_session_status_rescheduled_dict = event_session_status_rescheduled_instance.to_dict()
# create an instance of EventSessionStatusRescheduled from a dict
event_session_status_rescheduled_from_dict = EventSessionStatusRescheduled.from_dict(event_session_status_rescheduled_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



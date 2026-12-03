# EventSessionStatusTerminated


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.event_session_status_terminated import EventSessionStatusTerminated

# TODO update the JSON string below
json = "{}"
# create an instance of EventSessionStatusTerminated from a JSON string
event_session_status_terminated_instance = EventSessionStatusTerminated.from_json(json)
# print the JSON string representation of the object
print(EventSessionStatusTerminated.to_json())

# convert the object into a dict
event_session_status_terminated_dict = event_session_status_terminated_instance.to_dict()
# create an instance of EventSessionStatusTerminated from a dict
event_session_status_terminated_from_dict = EventSessionStatusTerminated.from_dict(event_session_status_terminated_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



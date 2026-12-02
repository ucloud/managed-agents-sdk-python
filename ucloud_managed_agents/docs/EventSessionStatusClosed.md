# EventSessionStatusClosed


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.event_session_status_closed import EventSessionStatusClosed

# TODO update the JSON string below
json = "{}"
# create an instance of EventSessionStatusClosed from a JSON string
event_session_status_closed_instance = EventSessionStatusClosed.from_json(json)
# print the JSON string representation of the object
print(EventSessionStatusClosed.to_json())

# convert the object into a dict
event_session_status_closed_dict = event_session_status_closed_instance.to_dict()
# create an instance of EventSessionStatusClosed from a dict
event_session_status_closed_from_dict = EventSessionStatusClosed.from_dict(event_session_status_closed_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



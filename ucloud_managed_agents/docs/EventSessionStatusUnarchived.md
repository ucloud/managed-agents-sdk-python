# EventSessionStatusUnarchived


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.event_session_status_unarchived import EventSessionStatusUnarchived

# TODO update the JSON string below
json = "{}"
# create an instance of EventSessionStatusUnarchived from a JSON string
event_session_status_unarchived_instance = EventSessionStatusUnarchived.from_json(json)
# print the JSON string representation of the object
print(EventSessionStatusUnarchived.to_json())

# convert the object into a dict
event_session_status_unarchived_dict = event_session_status_unarchived_instance.to_dict()
# create an instance of EventSessionStatusUnarchived from a dict
event_session_status_unarchived_from_dict = EventSessionStatusUnarchived.from_dict(event_session_status_unarchived_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# EventSessionStatusRunning


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.event_session_status_running import EventSessionStatusRunning

# TODO update the JSON string below
json = "{}"
# create an instance of EventSessionStatusRunning from a JSON string
event_session_status_running_instance = EventSessionStatusRunning.from_json(json)
# print the JSON string representation of the object
print(EventSessionStatusRunning.to_json())

# convert the object into a dict
event_session_status_running_dict = event_session_status_running_instance.to_dict()
# create an instance of EventSessionStatusRunning from a dict
event_session_status_running_from_dict = EventSessionStatusRunning.from_dict(event_session_status_running_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



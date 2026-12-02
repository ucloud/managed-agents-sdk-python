# EventSessionEnvironment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 
**generation** | **int** |  | 
**state** | **str** |  | 
**reason** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.event_session_environment import EventSessionEnvironment

# TODO update the JSON string below
json = "{}"
# create an instance of EventSessionEnvironment from a JSON string
event_session_environment_instance = EventSessionEnvironment.from_json(json)
# print the JSON string representation of the object
print(EventSessionEnvironment.to_json())

# convert the object into a dict
event_session_environment_dict = event_session_environment_instance.to_dict()
# create an instance of EventSessionEnvironment from a dict
event_session_environment_from_dict = EventSessionEnvironment.from_dict(event_session_environment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



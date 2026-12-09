# EventUserEnvironmentRetry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.event_user_environment_retry import EventUserEnvironmentRetry

# TODO update the JSON string below
json = "{}"
# create an instance of EventUserEnvironmentRetry from a JSON string
event_user_environment_retry_instance = EventUserEnvironmentRetry.from_json(json)
# print the JSON string representation of the object
print(EventUserEnvironmentRetry.to_json())

# convert the object into a dict
event_user_environment_retry_dict = event_user_environment_retry_instance.to_dict()
# create an instance of EventUserEnvironmentRetry from a dict
event_user_environment_retry_from_dict = EventUserEnvironmentRetry.from_dict(event_user_environment_retry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



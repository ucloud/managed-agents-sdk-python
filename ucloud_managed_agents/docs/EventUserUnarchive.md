# EventUserUnarchive


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.event_user_unarchive import EventUserUnarchive

# TODO update the JSON string below
json = "{}"
# create an instance of EventUserUnarchive from a JSON string
event_user_unarchive_instance = EventUserUnarchive.from_json(json)
# print the JSON string representation of the object
print(EventUserUnarchive.to_json())

# convert the object into a dict
event_user_unarchive_dict = event_user_unarchive_instance.to_dict()
# create an instance of EventUserUnarchive from a dict
event_user_unarchive_from_dict = EventUserUnarchive.from_dict(event_user_unarchive_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



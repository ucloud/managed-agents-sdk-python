# EventUserClose


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.event_user_close import EventUserClose

# TODO update the JSON string below
json = "{}"
# create an instance of EventUserClose from a JSON string
event_user_close_instance = EventUserClose.from_json(json)
# print the JSON string representation of the object
print(EventUserClose.to_json())

# convert the object into a dict
event_user_close_dict = event_user_close_instance.to_dict()
# create an instance of EventUserClose from a dict
event_user_close_from_dict = EventUserClose.from_dict(event_user_close_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



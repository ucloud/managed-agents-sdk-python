# EventUserInterrupt


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 
**target_input_event_id** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.event_user_interrupt import EventUserInterrupt

# TODO update the JSON string below
json = "{}"
# create an instance of EventUserInterrupt from a JSON string
event_user_interrupt_instance = EventUserInterrupt.from_json(json)
# print the JSON string representation of the object
print(EventUserInterrupt.to_json())

# convert the object into a dict
event_user_interrupt_dict = event_user_interrupt_instance.to_dict()
# create an instance of EventUserInterrupt from a dict
event_user_interrupt_from_dict = EventUserInterrupt.from_dict(event_user_interrupt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# EventUserToolConfirmation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 
**tool_use_id** | **str** |  | 
**result** | **str** |  | 
**deny_message** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.event_user_tool_confirmation import EventUserToolConfirmation

# TODO update the JSON string below
json = "{}"
# create an instance of EventUserToolConfirmation from a JSON string
event_user_tool_confirmation_instance = EventUserToolConfirmation.from_json(json)
# print the JSON string representation of the object
print(EventUserToolConfirmation.to_json())

# convert the object into a dict
event_user_tool_confirmation_dict = event_user_tool_confirmation_instance.to_dict()
# create an instance of EventUserToolConfirmation from a dict
event_user_tool_confirmation_from_dict = EventUserToolConfirmation.from_dict(event_user_tool_confirmation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



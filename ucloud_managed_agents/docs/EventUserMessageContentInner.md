# EventUserMessageContentInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**text** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.event_user_message_content_inner import EventUserMessageContentInner

# TODO update the JSON string below
json = "{}"
# create an instance of EventUserMessageContentInner from a JSON string
event_user_message_content_inner_instance = EventUserMessageContentInner.from_json(json)
# print the JSON string representation of the object
print(EventUserMessageContentInner.to_json())

# convert the object into a dict
event_user_message_content_inner_dict = event_user_message_content_inner_instance.to_dict()
# create an instance of EventUserMessageContentInner from a dict
event_user_message_content_inner_from_dict = EventUserMessageContentInner.from_dict(event_user_message_content_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



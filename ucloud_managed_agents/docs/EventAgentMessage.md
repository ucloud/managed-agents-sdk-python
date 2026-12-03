# EventAgentMessage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 
**content** | [**List[EventUserMessageContentInner]**](EventUserMessageContentInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.event_agent_message import EventAgentMessage

# TODO update the JSON string below
json = "{}"
# create an instance of EventAgentMessage from a JSON string
event_agent_message_instance = EventAgentMessage.from_json(json)
# print the JSON string representation of the object
print(EventAgentMessage.to_json())

# convert the object into a dict
event_agent_message_dict = event_agent_message_instance.to_dict()
# create an instance of EventAgentMessage from a dict
event_agent_message_from_dict = EventAgentMessage.from_dict(event_agent_message_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



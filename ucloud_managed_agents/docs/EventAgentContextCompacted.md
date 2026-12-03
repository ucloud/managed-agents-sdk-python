# EventAgentContextCompacted


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 
**reason** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.event_agent_context_compacted import EventAgentContextCompacted

# TODO update the JSON string below
json = "{}"
# create an instance of EventAgentContextCompacted from a JSON string
event_agent_context_compacted_instance = EventAgentContextCompacted.from_json(json)
# print the JSON string representation of the object
print(EventAgentContextCompacted.to_json())

# convert the object into a dict
event_agent_context_compacted_dict = event_agent_context_compacted_instance.to_dict()
# create an instance of EventAgentContextCompacted from a dict
event_agent_context_compacted_from_dict = EventAgentContextCompacted.from_dict(event_agent_context_compacted_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



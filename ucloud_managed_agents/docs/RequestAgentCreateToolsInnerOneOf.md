# RequestAgentCreateToolsInnerOneOf


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**configs** | [**List[RequestAgentCreateToolsInnerOneOfConfigsInner]**](RequestAgentCreateToolsInnerOneOfConfigsInner.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_agent_create_tools_inner_one_of import RequestAgentCreateToolsInnerOneOf

# TODO update the JSON string below
json = "{}"
# create an instance of RequestAgentCreateToolsInnerOneOf from a JSON string
request_agent_create_tools_inner_one_of_instance = RequestAgentCreateToolsInnerOneOf.from_json(json)
# print the JSON string representation of the object
print(RequestAgentCreateToolsInnerOneOf.to_json())

# convert the object into a dict
request_agent_create_tools_inner_one_of_dict = request_agent_create_tools_inner_one_of_instance.to_dict()
# create an instance of RequestAgentCreateToolsInnerOneOf from a dict
request_agent_create_tools_inner_one_of_from_dict = RequestAgentCreateToolsInnerOneOf.from_dict(request_agent_create_tools_inner_one_of_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



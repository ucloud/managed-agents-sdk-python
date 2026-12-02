# RequestAgentCreateToolsInnerOneOf2


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**mcp_server_name** | **str** |  | 
**default_config** | [**RequestAgentCreateToolsInnerOneOf2DefaultConfig**](RequestAgentCreateToolsInnerOneOf2DefaultConfig.md) |  | [optional] 
**configs** | [**List[RequestAgentCreateToolsInnerOneOf2ConfigsInner]**](RequestAgentCreateToolsInnerOneOf2ConfigsInner.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_agent_create_tools_inner_one_of2 import RequestAgentCreateToolsInnerOneOf2

# TODO update the JSON string below
json = "{}"
# create an instance of RequestAgentCreateToolsInnerOneOf2 from a JSON string
request_agent_create_tools_inner_one_of2_instance = RequestAgentCreateToolsInnerOneOf2.from_json(json)
# print the JSON string representation of the object
print(RequestAgentCreateToolsInnerOneOf2.to_json())

# convert the object into a dict
request_agent_create_tools_inner_one_of2_dict = request_agent_create_tools_inner_one_of2_instance.to_dict()
# create an instance of RequestAgentCreateToolsInnerOneOf2 from a dict
request_agent_create_tools_inner_one_of2_from_dict = RequestAgentCreateToolsInnerOneOf2.from_dict(request_agent_create_tools_inner_one_of2_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



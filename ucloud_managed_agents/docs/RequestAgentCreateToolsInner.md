# RequestAgentCreateToolsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**configs** | [**List[RequestAgentCreateToolsInnerOneOf2ConfigsInner]**](RequestAgentCreateToolsInnerOneOf2ConfigsInner.md) |  | [optional] 
**name** | **str** |  | 
**description** | **str** |  | 
**input_schema** | [**RequestAgentCreateToolsInnerOneOf1InputSchema**](RequestAgentCreateToolsInnerOneOf1InputSchema.md) |  | 
**mcp_server_name** | **str** |  | 
**default_config** | [**RequestAgentCreateToolsInnerOneOf2DefaultConfig**](RequestAgentCreateToolsInnerOneOf2DefaultConfig.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_agent_create_tools_inner import RequestAgentCreateToolsInner

# TODO update the JSON string below
json = "{}"
# create an instance of RequestAgentCreateToolsInner from a JSON string
request_agent_create_tools_inner_instance = RequestAgentCreateToolsInner.from_json(json)
# print the JSON string representation of the object
print(RequestAgentCreateToolsInner.to_json())

# convert the object into a dict
request_agent_create_tools_inner_dict = request_agent_create_tools_inner_instance.to_dict()
# create an instance of RequestAgentCreateToolsInner from a dict
request_agent_create_tools_inner_from_dict = RequestAgentCreateToolsInner.from_dict(request_agent_create_tools_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



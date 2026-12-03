# RequestAgentCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**model** | [**RequestAgentCreateModel**](RequestAgentCreateModel.md) |  | 
**system** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**tools** | [**List[RequestAgentCreateToolsInner]**](RequestAgentCreateToolsInner.md) |  | [optional] 
**mcp_servers** | [**List[RequestAgentCreateMcpServersInner]**](RequestAgentCreateMcpServersInner.md) |  | [optional] 
**skills** | [**List[RequestAgentCreateSkillsInner]**](RequestAgentCreateSkillsInner.md) |  | [optional] 
**workspace_agents_md** | **bool** |  | [optional] 
**context_management** | [**List[RequestAgentCreateContextManagementInner]**](RequestAgentCreateContextManagementInner.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_agent_create import RequestAgentCreate

# TODO update the JSON string below
json = "{}"
# create an instance of RequestAgentCreate from a JSON string
request_agent_create_instance = RequestAgentCreate.from_json(json)
# print the JSON string representation of the object
print(RequestAgentCreate.to_json())

# convert the object into a dict
request_agent_create_dict = request_agent_create_instance.to_dict()
# create an instance of RequestAgentCreate from a dict
request_agent_create_from_dict = RequestAgentCreate.from_dict(request_agent_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



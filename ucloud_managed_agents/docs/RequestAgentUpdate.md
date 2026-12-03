# RequestAgentUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **int** |  | [optional] 
**name** | **str** |  | [optional] 
**model** | [**RequestAgentCreateModel**](RequestAgentCreateModel.md) |  | [optional] 
**system** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**tools** | [**List[RequestAgentCreateToolsInner]**](RequestAgentCreateToolsInner.md) |  | [optional] 
**mcp_servers** | [**List[RequestAgentCreateMcpServersInner]**](RequestAgentCreateMcpServersInner.md) |  | [optional] 
**skills** | [**List[RequestAgentCreateSkillsInner]**](RequestAgentCreateSkillsInner.md) |  | [optional] 
**workspace_agents_md** | **bool** |  | [optional] 
**context_management** | [**List[RequestAgentCreateContextManagementInner]**](RequestAgentCreateContextManagementInner.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_agent_update import RequestAgentUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of RequestAgentUpdate from a JSON string
request_agent_update_instance = RequestAgentUpdate.from_json(json)
# print the JSON string representation of the object
print(RequestAgentUpdate.to_json())

# convert the object into a dict
request_agent_update_dict = request_agent_update_instance.to_dict()
# create an instance of RequestAgentUpdate from a dict
request_agent_update_from_dict = RequestAgentUpdate.from_dict(request_agent_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



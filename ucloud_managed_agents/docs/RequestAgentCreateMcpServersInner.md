# RequestAgentCreateMcpServersInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**name** | **str** |  | 
**url** | **str** |  | 
**source** | **str** |  | [optional] 
**auth** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_agent_create_mcp_servers_inner import RequestAgentCreateMcpServersInner

# TODO update the JSON string below
json = "{}"
# create an instance of RequestAgentCreateMcpServersInner from a JSON string
request_agent_create_mcp_servers_inner_instance = RequestAgentCreateMcpServersInner.from_json(json)
# print the JSON string representation of the object
print(RequestAgentCreateMcpServersInner.to_json())

# convert the object into a dict
request_agent_create_mcp_servers_inner_dict = request_agent_create_mcp_servers_inner_instance.to_dict()
# create an instance of RequestAgentCreateMcpServersInner from a dict
request_agent_create_mcp_servers_inner_from_dict = RequestAgentCreateMcpServersInner.from_dict(request_agent_create_mcp_servers_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



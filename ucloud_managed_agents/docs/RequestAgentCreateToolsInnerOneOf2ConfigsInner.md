# RequestAgentCreateToolsInnerOneOf2ConfigsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**enabled** | **bool** |  | [optional] 
**effect** | **str** |  | [optional] 
**permission_policy** | [**RequestAgentCreateToolsInnerOneOfConfigsInnerPermissionPolicy**](RequestAgentCreateToolsInnerOneOfConfigsInnerPermissionPolicy.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_agent_create_tools_inner_one_of2_configs_inner import RequestAgentCreateToolsInnerOneOf2ConfigsInner

# TODO update the JSON string below
json = "{}"
# create an instance of RequestAgentCreateToolsInnerOneOf2ConfigsInner from a JSON string
request_agent_create_tools_inner_one_of2_configs_inner_instance = RequestAgentCreateToolsInnerOneOf2ConfigsInner.from_json(json)
# print the JSON string representation of the object
print(RequestAgentCreateToolsInnerOneOf2ConfigsInner.to_json())

# convert the object into a dict
request_agent_create_tools_inner_one_of2_configs_inner_dict = request_agent_create_tools_inner_one_of2_configs_inner_instance.to_dict()
# create an instance of RequestAgentCreateToolsInnerOneOf2ConfigsInner from a dict
request_agent_create_tools_inner_one_of2_configs_inner_from_dict = RequestAgentCreateToolsInnerOneOf2ConfigsInner.from_dict(request_agent_create_tools_inner_one_of2_configs_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



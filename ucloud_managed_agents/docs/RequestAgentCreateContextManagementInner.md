# RequestAgentCreateContextManagementInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**compact_threshold** | **int** |  | [optional] 
**instructions** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_agent_create_context_management_inner import RequestAgentCreateContextManagementInner

# TODO update the JSON string below
json = "{}"
# create an instance of RequestAgentCreateContextManagementInner from a JSON string
request_agent_create_context_management_inner_instance = RequestAgentCreateContextManagementInner.from_json(json)
# print the JSON string representation of the object
print(RequestAgentCreateContextManagementInner.to_json())

# convert the object into a dict
request_agent_create_context_management_inner_dict = request_agent_create_context_management_inner_instance.to_dict()
# create an instance of RequestAgentCreateContextManagementInner from a dict
request_agent_create_context_management_inner_from_dict = RequestAgentCreateContextManagementInner.from_dict(request_agent_create_context_management_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



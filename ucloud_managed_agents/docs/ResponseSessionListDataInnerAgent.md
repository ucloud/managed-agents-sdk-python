# ResponseSessionListDataInnerAgent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**version** | **int** |  | 
**type** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**system** | **str** |  | [optional] 
**model** | [**ResponseSessionListDataInnerAgentModel**](ResponseSessionListDataInnerAgentModel.md) |  | [optional] 
**tools** | **List[object]** |  | [optional] 
**mcp_servers** | **List[object]** |  | [optional] 
**skills** | [**List[ResponseSessionListDataInnerAgentSkillsInner]**](ResponseSessionListDataInnerAgentSkillsInner.md) |  | [optional] 
**workspace_agents_md** | **bool** |  | [optional] 
**context_management** | **List[object]** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.response_session_list_data_inner_agent import ResponseSessionListDataInnerAgent

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSessionListDataInnerAgent from a JSON string
response_session_list_data_inner_agent_instance = ResponseSessionListDataInnerAgent.from_json(json)
# print the JSON string representation of the object
print(ResponseSessionListDataInnerAgent.to_json())

# convert the object into a dict
response_session_list_data_inner_agent_dict = response_session_list_data_inner_agent_instance.to_dict()
# create an instance of ResponseSessionListDataInnerAgent from a dict
response_session_list_data_inner_agent_from_dict = ResponseSessionListDataInnerAgent.from_dict(response_session_list_data_inner_agent_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



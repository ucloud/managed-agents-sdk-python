# ResponseAgentListDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**version** | **int** |  | 
**name** | **str** |  | 
**description** | **str** |  | 
**system** | **str** |  | 
**model** | [**ResponseAgentListDataInnerModel**](ResponseAgentListDataInnerModel.md) |  | 
**tools** | **List[object]** |  | 
**mcp_servers** | **List[object]** |  | 
**skills** | [**List[ResponseAgentListDataInnerSkillsInner]**](ResponseAgentListDataInnerSkillsInner.md) |  | 
**workspace_agents_md** | **bool** |  | 
**context_management** | **List[object]** |  | 
**created_by** | **str** |  | 
**created_at** | **str** |  | 
**updated_at** | **str** |  | 
**archived_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_agent_list_data_inner import ResponseAgentListDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseAgentListDataInner from a JSON string
response_agent_list_data_inner_instance = ResponseAgentListDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseAgentListDataInner.to_json())

# convert the object into a dict
response_agent_list_data_inner_dict = response_agent_list_data_inner_instance.to_dict()
# create an instance of ResponseAgentListDataInner from a dict
response_agent_list_data_inner_from_dict = ResponseAgentListDataInner.from_dict(response_agent_list_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



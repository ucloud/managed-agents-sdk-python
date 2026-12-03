# ResponseSkillAgentListDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent_id** | **str** |  | 
**agent_name** | **str** |  | 
**agent_version** | **int** |  | 
**pinned_version** | **str** |  | 
**latest_version** | **str** |  | 
**outdated** | **bool** |  | 
**bound_as_latest** | **bool** |  | 

## Example

```python
from ucloud_managed_agents.models.response_skill_agent_list_data_inner import ResponseSkillAgentListDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillAgentListDataInner from a JSON string
response_skill_agent_list_data_inner_instance = ResponseSkillAgentListDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillAgentListDataInner.to_json())

# convert the object into a dict
response_skill_agent_list_data_inner_dict = response_skill_agent_list_data_inner_instance.to_dict()
# create an instance of ResponseSkillAgentListDataInner from a dict
response_skill_agent_list_data_inner_from_dict = ResponseSkillAgentListDataInner.from_dict(response_skill_agent_list_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ResponseSkillAgentList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseSkillAgentListDataInner]**](ResponseSkillAgentListDataInner.md) |  | 
**next_page** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_skill_agent_list import ResponseSkillAgentList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillAgentList from a JSON string
response_skill_agent_list_instance = ResponseSkillAgentList.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillAgentList.to_json())

# convert the object into a dict
response_skill_agent_list_dict = response_skill_agent_list_instance.to_dict()
# create an instance of ResponseSkillAgentList from a dict
response_skill_agent_list_from_dict = ResponseSkillAgentList.from_dict(response_skill_agent_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



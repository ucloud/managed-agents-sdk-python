# RequestAgentCreateSkillsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**skill_id** | **str** |  | 
**version** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_agent_create_skills_inner import RequestAgentCreateSkillsInner

# TODO update the JSON string below
json = "{}"
# create an instance of RequestAgentCreateSkillsInner from a JSON string
request_agent_create_skills_inner_instance = RequestAgentCreateSkillsInner.from_json(json)
# print the JSON string representation of the object
print(RequestAgentCreateSkillsInner.to_json())

# convert the object into a dict
request_agent_create_skills_inner_dict = request_agent_create_skills_inner_instance.to_dict()
# create an instance of RequestAgentCreateSkillsInner from a dict
request_agent_create_skills_inner_from_dict = RequestAgentCreateSkillsInner.from_dict(request_agent_create_skills_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



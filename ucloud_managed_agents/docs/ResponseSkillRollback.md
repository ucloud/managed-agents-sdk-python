# ResponseSkillRollback


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**latest_version** | **str** |  | 
**seq** | **int** |  | [optional] 
**unchanged** | **bool** |  | 

## Example

```python
from ucloud_managed_agents.models.response_skill_rollback import ResponseSkillRollback

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillRollback from a JSON string
response_skill_rollback_instance = ResponseSkillRollback.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillRollback.to_json())

# convert the object into a dict
response_skill_rollback_dict = response_skill_rollback_instance.to_dict()
# create an instance of ResponseSkillRollback from a dict
response_skill_rollback_from_dict = ResponseSkillRollback.from_dict(response_skill_rollback_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



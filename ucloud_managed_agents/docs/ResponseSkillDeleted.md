# ResponseSkillDeleted


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**referenced_by_agents** | **List[str]** |  | 

## Example

```python
from ucloud_managed_agents.models.response_skill_deleted import ResponseSkillDeleted

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillDeleted from a JSON string
response_skill_deleted_instance = ResponseSkillDeleted.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillDeleted.to_json())

# convert the object into a dict
response_skill_deleted_dict = response_skill_deleted_instance.to_dict()
# create an instance of ResponseSkillDeleted from a dict
response_skill_deleted_from_dict = ResponseSkillDeleted.from_dict(response_skill_deleted_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



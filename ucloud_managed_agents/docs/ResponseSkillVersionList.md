# ResponseSkillVersionList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseSkillVersionListDataInner]**](ResponseSkillVersionListDataInner.md) |  | 
**next_page** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_skill_version_list import ResponseSkillVersionList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillVersionList from a JSON string
response_skill_version_list_instance = ResponseSkillVersionList.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillVersionList.to_json())

# convert the object into a dict
response_skill_version_list_dict = response_skill_version_list_instance.to_dict()
# create an instance of ResponseSkillVersionList from a dict
response_skill_version_list_from_dict = ResponseSkillVersionList.from_dict(response_skill_version_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



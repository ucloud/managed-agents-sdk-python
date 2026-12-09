# ResponseSkillVersionContent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**skill_id** | **str** |  | 
**version** | **str** |  | 
**name** | **str** |  | 
**description** | **str** |  | 
**created_at** | **str** |  | 
**source** | [**ResponseSkillDetailSource**](ResponseSkillDetailSource.md) |  | [optional] 
**files** | [**List[ResponseSkillVersionContentFilesInner]**](ResponseSkillVersionContentFilesInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_skill_version_content import ResponseSkillVersionContent

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillVersionContent from a JSON string
response_skill_version_content_instance = ResponseSkillVersionContent.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillVersionContent.to_json())

# convert the object into a dict
response_skill_version_content_dict = response_skill_version_content_instance.to_dict()
# create an instance of ResponseSkillVersionContent from a dict
response_skill_version_content_from_dict = ResponseSkillVersionContent.from_dict(response_skill_version_content_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



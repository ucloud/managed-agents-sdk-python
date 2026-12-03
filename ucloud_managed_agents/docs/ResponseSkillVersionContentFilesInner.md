# ResponseSkillVersionContentFilesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** |  | 
**size_bytes** | **int** |  | 
**encoding** | **str** |  | [optional] 
**content** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_skill_version_content_files_inner import ResponseSkillVersionContentFilesInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillVersionContentFilesInner from a JSON string
response_skill_version_content_files_inner_instance = ResponseSkillVersionContentFilesInner.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillVersionContentFilesInner.to_json())

# convert the object into a dict
response_skill_version_content_files_inner_dict = response_skill_version_content_files_inner_instance.to_dict()
# create an instance of ResponseSkillVersionContentFilesInner from a dict
response_skill_version_content_files_inner_from_dict = ResponseSkillVersionContentFilesInner.from_dict(response_skill_version_content_files_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



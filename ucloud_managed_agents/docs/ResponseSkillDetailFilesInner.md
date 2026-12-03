# ResponseSkillDetailFilesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** |  | 
**size_bytes** | **int** |  | 
**encoding** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.response_skill_detail_files_inner import ResponseSkillDetailFilesInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillDetailFilesInner from a JSON string
response_skill_detail_files_inner_instance = ResponseSkillDetailFilesInner.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillDetailFilesInner.to_json())

# convert the object into a dict
response_skill_detail_files_inner_dict = response_skill_detail_files_inner_instance.to_dict()
# create an instance of ResponseSkillDetailFilesInner from a dict
response_skill_detail_files_inner_from_dict = ResponseSkillDetailFilesInner.from_dict(response_skill_detail_files_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



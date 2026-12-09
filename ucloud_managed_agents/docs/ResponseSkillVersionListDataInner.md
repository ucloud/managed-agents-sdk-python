# ResponseSkillVersionListDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**seq** | **int** |  | 
**version** | **str** |  | 
**cause** | **str** |  | 
**from_version** | **str** |  | 
**name** | **str** |  | 
**description** | **str** |  | 
**file_count** | **int** |  | 
**size_bytes** | **int** |  | 
**source** | [**ResponseSkillDetailSource**](ResponseSkillDetailSource.md) |  | 
**latest** | **bool** |  | 
**created_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_skill_version_list_data_inner import ResponseSkillVersionListDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillVersionListDataInner from a JSON string
response_skill_version_list_data_inner_instance = ResponseSkillVersionListDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillVersionListDataInner.to_json())

# convert the object into a dict
response_skill_version_list_data_inner_dict = response_skill_version_list_data_inner_instance.to_dict()
# create an instance of ResponseSkillVersionListDataInner from a dict
response_skill_version_list_data_inner_from_dict = ResponseSkillVersionListDataInner.from_dict(response_skill_version_list_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



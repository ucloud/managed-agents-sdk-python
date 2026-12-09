# ResponseSkillDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**source_type** | **str** |  | 
**display_title** | **str** |  | 
**latest_version** | **str** |  | 
**name** | **str** |  | 
**description** | **str** |  | 
**files** | [**List[ResponseSkillDetailFilesInner]**](ResponseSkillDetailFilesInner.md) |  | 
**source** | [**ResponseSkillDetailSource**](ResponseSkillDetailSource.md) |  | 
**protection_enabled** | **bool** |  | 
**publication_count** | **int** |  | 
**created_at** | **str** |  | 
**updated_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_skill_detail import ResponseSkillDetail

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillDetail from a JSON string
response_skill_detail_instance = ResponseSkillDetail.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillDetail.to_json())

# convert the object into a dict
response_skill_detail_dict = response_skill_detail_instance.to_dict()
# create an instance of ResponseSkillDetail from a dict
response_skill_detail_from_dict = ResponseSkillDetail.from_dict(response_skill_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



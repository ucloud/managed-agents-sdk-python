# ResponseSkillListDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**display_title** | **str** |  | 
**name** | **str** |  | 
**description** | **str** |  | 
**source_type** | **str** |  | 
**latest_version** | **str** |  | 
**protection_enabled** | **bool** |  | 
**publication_count** | **int** |  | 
**updated_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_skill_list_data_inner import ResponseSkillListDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillListDataInner from a JSON string
response_skill_list_data_inner_instance = ResponseSkillListDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillListDataInner.to_json())

# convert the object into a dict
response_skill_list_data_inner_dict = response_skill_list_data_inner_instance.to_dict()
# create an instance of ResponseSkillListDataInner from a dict
response_skill_list_data_inner_from_dict = ResponseSkillListDataInner.from_dict(response_skill_list_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



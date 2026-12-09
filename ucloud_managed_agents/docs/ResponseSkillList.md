# ResponseSkillList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseSkillListDataInner]**](ResponseSkillListDataInner.md) |  | 
**next_page** | **str** |  | 
**total_count** | **int** |  | 

## Example

```python
from ucloud_managed_agents.models.response_skill_list import ResponseSkillList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillList from a JSON string
response_skill_list_instance = ResponseSkillList.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillList.to_json())

# convert the object into a dict
response_skill_list_dict = response_skill_list_instance.to_dict()
# create an instance of ResponseSkillList from a dict
response_skill_list_from_dict = ResponseSkillList.from_dict(response_skill_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ResponseSkillWrite


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**display_title** | **str** |  | 
**name** | **str** |  | 
**latest_version** | **str** |  | 
**version** | **str** |  | 
**seq** | **int** |  | 
**unchanged** | **bool** |  | 
**size_bytes** | **int** |  | 

## Example

```python
from ucloud_managed_agents.models.response_skill_write import ResponseSkillWrite

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSkillWrite from a JSON string
response_skill_write_instance = ResponseSkillWrite.from_json(json)
# print the JSON string representation of the object
print(ResponseSkillWrite.to_json())

# convert the object into a dict
response_skill_write_dict = response_skill_write_instance.to_dict()
# create an instance of ResponseSkillWrite from a dict
response_skill_write_from_dict = ResponseSkillWrite.from_dict(response_skill_write_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



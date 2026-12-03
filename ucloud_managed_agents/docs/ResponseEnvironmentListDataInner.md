# ResponseEnvironmentListDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**name** | **str** |  | 
**config** | [**ResponseEnvironmentListDataInnerConfig**](ResponseEnvironmentListDataInnerConfig.md) |  | 
**is_base** | **bool** |  | 
**script** | **str** |  | [optional] 
**base_environment_id** | **str** |  | [optional] 
**archived_at** | **str** |  | [optional] 
**available** | **bool** |  | 
**unavailable_reason** | **str** |  | [optional] 
**created_by** | **str** |  | 
**session_count** | **int** |  | 
**created_at** | **str** |  | 
**updated_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_environment_list_data_inner import ResponseEnvironmentListDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseEnvironmentListDataInner from a JSON string
response_environment_list_data_inner_instance = ResponseEnvironmentListDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseEnvironmentListDataInner.to_json())

# convert the object into a dict
response_environment_list_data_inner_dict = response_environment_list_data_inner_instance.to_dict()
# create an instance of ResponseEnvironmentListDataInner from a dict
response_environment_list_data_inner_from_dict = ResponseEnvironmentListDataInner.from_dict(response_environment_list_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



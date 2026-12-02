# ResponseSessionListDataInnerResourcesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**file_id** | **str** |  | 
**mount_path** | **str** |  | 
**created_at** | **str** |  | 
**updated_at** | **str** |  | 
**storage_binding_id** | **str** |  | 
**sub_prefix** | **str** |  | 
**mode** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_session_list_data_inner_resources_inner import ResponseSessionListDataInnerResourcesInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSessionListDataInnerResourcesInner from a JSON string
response_session_list_data_inner_resources_inner_instance = ResponseSessionListDataInnerResourcesInner.from_json(json)
# print the JSON string representation of the object
print(ResponseSessionListDataInnerResourcesInner.to_json())

# convert the object into a dict
response_session_list_data_inner_resources_inner_dict = response_session_list_data_inner_resources_inner_instance.to_dict()
# create an instance of ResponseSessionListDataInnerResourcesInner from a dict
response_session_list_data_inner_resources_inner_from_dict = ResponseSessionListDataInnerResourcesInner.from_dict(response_session_list_data_inner_resources_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



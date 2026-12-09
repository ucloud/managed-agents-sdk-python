# ResponseStorageBindingListDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**name** | **str** |  | 
**endpoint** | **str** |  | 
**bucket** | **str** |  | 
**prefix** | **str** |  | 
**purpose** | **str** |  | 
**created_at** | **str** |  | 
**references** | [**ResponseStorageBindingListDataInnerReferences**](ResponseStorageBindingListDataInnerReferences.md) |  | [optional] 
**capabilities** | [**ResponseStorageBindingListDataInnerCapabilities**](ResponseStorageBindingListDataInnerCapabilities.md) |  | 
**verified_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_storage_binding_list_data_inner import ResponseStorageBindingListDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseStorageBindingListDataInner from a JSON string
response_storage_binding_list_data_inner_instance = ResponseStorageBindingListDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseStorageBindingListDataInner.to_json())

# convert the object into a dict
response_storage_binding_list_data_inner_dict = response_storage_binding_list_data_inner_instance.to_dict()
# create an instance of ResponseStorageBindingListDataInner from a dict
response_storage_binding_list_data_inner_from_dict = ResponseStorageBindingListDataInner.from_dict(response_storage_binding_list_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



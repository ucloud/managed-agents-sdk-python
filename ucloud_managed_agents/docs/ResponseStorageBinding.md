# ResponseStorageBinding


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
from ucloud_managed_agents.models.response_storage_binding import ResponseStorageBinding

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseStorageBinding from a JSON string
response_storage_binding_instance = ResponseStorageBinding.from_json(json)
# print the JSON string representation of the object
print(ResponseStorageBinding.to_json())

# convert the object into a dict
response_storage_binding_dict = response_storage_binding_instance.to_dict()
# create an instance of ResponseStorageBinding from a dict
response_storage_binding_from_dict = ResponseStorageBinding.from_dict(response_storage_binding_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



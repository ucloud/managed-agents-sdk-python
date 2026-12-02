# ResponseStorageBindingReferences


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**storage_binding_id** | **str** |  | 
**environments** | [**List[ResponseStorageBindingReferencesEnvironmentsInner]**](ResponseStorageBindingReferencesEnvironmentsInner.md) |  | 
**sessions** | [**List[ResponseStorageBindingReferencesSessionsInner]**](ResponseStorageBindingReferencesSessionsInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_storage_binding_references import ResponseStorageBindingReferences

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseStorageBindingReferences from a JSON string
response_storage_binding_references_instance = ResponseStorageBindingReferences.from_json(json)
# print the JSON string representation of the object
print(ResponseStorageBindingReferences.to_json())

# convert the object into a dict
response_storage_binding_references_dict = response_storage_binding_references_instance.to_dict()
# create an instance of ResponseStorageBindingReferences from a dict
response_storage_binding_references_from_dict = ResponseStorageBindingReferences.from_dict(response_storage_binding_references_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



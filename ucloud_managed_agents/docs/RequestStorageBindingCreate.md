# RequestStorageBindingCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**endpoint** | **str** |  | 
**bucket** | **str** |  | 
**prefix** | **str** |  | [optional] 
**purpose** | **str** |  | [optional] 
**access_key** | **str** |  | 
**secret_key** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.request_storage_binding_create import RequestStorageBindingCreate

# TODO update the JSON string below
json = "{}"
# create an instance of RequestStorageBindingCreate from a JSON string
request_storage_binding_create_instance = RequestStorageBindingCreate.from_json(json)
# print the JSON string representation of the object
print(RequestStorageBindingCreate.to_json())

# convert the object into a dict
request_storage_binding_create_dict = request_storage_binding_create_instance.to_dict()
# create an instance of RequestStorageBindingCreate from a dict
request_storage_binding_create_from_dict = RequestStorageBindingCreate.from_dict(request_storage_binding_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



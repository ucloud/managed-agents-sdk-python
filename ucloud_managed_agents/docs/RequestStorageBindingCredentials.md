# RequestStorageBindingCredentials


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**access_key** | **str** |  | 
**secret_key** | **str** |  | 
**purpose** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_storage_binding_credentials import RequestStorageBindingCredentials

# TODO update the JSON string below
json = "{}"
# create an instance of RequestStorageBindingCredentials from a JSON string
request_storage_binding_credentials_instance = RequestStorageBindingCredentials.from_json(json)
# print the JSON string representation of the object
print(RequestStorageBindingCredentials.to_json())

# convert the object into a dict
request_storage_binding_credentials_dict = request_storage_binding_credentials_instance.to_dict()
# create an instance of RequestStorageBindingCredentials from a dict
request_storage_binding_credentials_from_dict = RequestStorageBindingCredentials.from_dict(request_storage_binding_credentials_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ResponseVaultDeleted


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**deleted** | **bool** |  | 

## Example

```python
from ucloud_managed_agents.models.response_vault_deleted import ResponseVaultDeleted

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseVaultDeleted from a JSON string
response_vault_deleted_instance = ResponseVaultDeleted.from_json(json)
# print the JSON string representation of the object
print(ResponseVaultDeleted.to_json())

# convert the object into a dict
response_vault_deleted_dict = response_vault_deleted_instance.to_dict()
# create an instance of ResponseVaultDeleted from a dict
response_vault_deleted_from_dict = ResponseVaultDeleted.from_dict(response_vault_deleted_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# RequestVaultCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.request_vault_create import RequestVaultCreate

# TODO update the JSON string below
json = "{}"
# create an instance of RequestVaultCreate from a JSON string
request_vault_create_instance = RequestVaultCreate.from_json(json)
# print the JSON string representation of the object
print(RequestVaultCreate.to_json())

# convert the object into a dict
request_vault_create_dict = request_vault_create_instance.to_dict()
# create an instance of RequestVaultCreate from a dict
request_vault_create_from_dict = RequestVaultCreate.from_dict(request_vault_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



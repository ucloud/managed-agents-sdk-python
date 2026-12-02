# ResponseVault


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**name** | **str** |  | 
**credential_count** | **int** |  | 
**created_by** | **str** |  | 
**created_at** | **str** |  | 
**updated_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_vault import ResponseVault

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseVault from a JSON string
response_vault_instance = ResponseVault.from_json(json)
# print the JSON string representation of the object
print(ResponseVault.to_json())

# convert the object into a dict
response_vault_dict = response_vault_instance.to_dict()
# create an instance of ResponseVault from a dict
response_vault_from_dict = ResponseVault.from_dict(response_vault_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



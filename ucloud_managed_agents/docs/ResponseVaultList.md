# ResponseVaultList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseVaultListDataInner]**](ResponseVaultListDataInner.md) |  | 
**next_page** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_vault_list import ResponseVaultList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseVaultList from a JSON string
response_vault_list_instance = ResponseVaultList.from_json(json)
# print the JSON string representation of the object
print(ResponseVaultList.to_json())

# convert the object into a dict
response_vault_list_dict = response_vault_list_instance.to_dict()
# create an instance of ResponseVaultList from a dict
response_vault_list_from_dict = ResponseVaultList.from_dict(response_vault_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



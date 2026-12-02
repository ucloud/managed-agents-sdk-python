# ResponseCredentialList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseCredentialListDataInner]**](ResponseCredentialListDataInner.md) |  | 
**next_page** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_credential_list import ResponseCredentialList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseCredentialList from a JSON string
response_credential_list_instance = ResponseCredentialList.from_json(json)
# print the JSON string representation of the object
print(ResponseCredentialList.to_json())

# convert the object into a dict
response_credential_list_dict = response_credential_list_instance.to_dict()
# create an instance of ResponseCredentialList from a dict
response_credential_list_from_dict = ResponseCredentialList.from_dict(response_credential_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



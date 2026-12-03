# RequestCredentialCreateAuth


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**token** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.request_credential_create_auth import RequestCredentialCreateAuth

# TODO update the JSON string below
json = "{}"
# create an instance of RequestCredentialCreateAuth from a JSON string
request_credential_create_auth_instance = RequestCredentialCreateAuth.from_json(json)
# print the JSON string representation of the object
print(RequestCredentialCreateAuth.to_json())

# convert the object into a dict
request_credential_create_auth_dict = request_credential_create_auth_instance.to_dict()
# create an instance of RequestCredentialCreateAuth from a dict
request_credential_create_auth_from_dict = RequestCredentialCreateAuth.from_dict(request_credential_create_auth_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



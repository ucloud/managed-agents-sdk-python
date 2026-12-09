# RequestCredentialUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**display_name** | **str** |  | [optional] 
**auth** | [**RequestCredentialCreateAuth**](RequestCredentialCreateAuth.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_credential_update import RequestCredentialUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of RequestCredentialUpdate from a JSON string
request_credential_update_instance = RequestCredentialUpdate.from_json(json)
# print the JSON string representation of the object
print(RequestCredentialUpdate.to_json())

# convert the object into a dict
request_credential_update_dict = request_credential_update_instance.to_dict()
# create an instance of RequestCredentialUpdate from a dict
request_credential_update_from_dict = RequestCredentialUpdate.from_dict(request_credential_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



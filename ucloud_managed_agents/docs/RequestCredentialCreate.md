# RequestCredentialCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**display_name** | **str** |  | 
**mcp_server_url** | **str** |  | 
**auth** | [**RequestCredentialCreateAuth**](RequestCredentialCreateAuth.md) |  | 

## Example

```python
from ucloud_managed_agents.models.request_credential_create import RequestCredentialCreate

# TODO update the JSON string below
json = "{}"
# create an instance of RequestCredentialCreate from a JSON string
request_credential_create_instance = RequestCredentialCreate.from_json(json)
# print the JSON string representation of the object
print(RequestCredentialCreate.to_json())

# convert the object into a dict
request_credential_create_dict = request_credential_create_instance.to_dict()
# create an instance of RequestCredentialCreate from a dict
request_credential_create_from_dict = RequestCredentialCreate.from_dict(request_credential_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



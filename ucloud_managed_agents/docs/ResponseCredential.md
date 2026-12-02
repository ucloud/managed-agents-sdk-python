# ResponseCredential


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**vault_id** | **str** |  | 
**display_name** | **str** |  | 
**mcp_server_url** | **str** |  | 
**auth** | [**ResponseCredentialAuth**](ResponseCredentialAuth.md) |  | 
**state** | **str** |  | 
**version** | **int** |  | 
**fingerprint** | **str** |  | 
**created_by** | **str** |  | 
**created_at** | **str** |  | 
**updated_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_credential import ResponseCredential

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseCredential from a JSON string
response_credential_instance = ResponseCredential.from_json(json)
# print the JSON string representation of the object
print(ResponseCredential.to_json())

# convert the object into a dict
response_credential_dict = response_credential_instance.to_dict()
# create an instance of ResponseCredential from a dict
response_credential_from_dict = ResponseCredential.from_dict(response_credential_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



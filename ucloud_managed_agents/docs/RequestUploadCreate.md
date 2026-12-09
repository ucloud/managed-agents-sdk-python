# RequestUploadCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filename** | **str** |  | 
**size_bytes** | **int** |  | 
**sha256** | **str** |  | [optional] 
**expires_in_seconds** | **int** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_upload_create import RequestUploadCreate

# TODO update the JSON string below
json = "{}"
# create an instance of RequestUploadCreate from a JSON string
request_upload_create_instance = RequestUploadCreate.from_json(json)
# print the JSON string representation of the object
print(RequestUploadCreate.to_json())

# convert the object into a dict
request_upload_create_dict = request_upload_create_instance.to_dict()
# create an instance of RequestUploadCreate from a dict
request_upload_create_from_dict = RequestUploadCreate.from_dict(request_upload_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



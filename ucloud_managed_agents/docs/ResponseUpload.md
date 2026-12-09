# ResponseUpload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**filename** | **str** |  | 
**mime_type** | **str** |  | 
**size_bytes** | **int** |  | 
**part_size** | **int** |  | 
**part_count** | **int** |  | 
**state** | **str** |  | 
**sha256** | **str** |  | [optional] 
**parts** | [**List[ResponseUploadPartsInner]**](ResponseUploadPartsInner.md) |  | 
**file_id** | **str** |  | 
**created_at** | **str** |  | 
**expires_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_upload import ResponseUpload

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseUpload from a JSON string
response_upload_instance = ResponseUpload.from_json(json)
# print the JSON string representation of the object
print(ResponseUpload.to_json())

# convert the object into a dict
response_upload_dict = response_upload_instance.to_dict()
# create an instance of ResponseUpload from a dict
response_upload_from_dict = ResponseUpload.from_dict(response_upload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



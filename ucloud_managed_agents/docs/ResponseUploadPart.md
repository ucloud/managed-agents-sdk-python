# ResponseUploadPart


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**part_number** | **int** |  | 
**size_bytes** | **int** |  | 
**sha256** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_upload_part import ResponseUploadPart

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseUploadPart from a JSON string
response_upload_part_instance = ResponseUploadPart.from_json(json)
# print the JSON string representation of the object
print(ResponseUploadPart.to_json())

# convert the object into a dict
response_upload_part_dict = response_upload_part_instance.to_dict()
# create an instance of ResponseUploadPart from a dict
response_upload_part_from_dict = ResponseUploadPart.from_dict(response_upload_part_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



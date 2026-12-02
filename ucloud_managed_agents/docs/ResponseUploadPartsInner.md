# ResponseUploadPartsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**part_number** | **int** |  | 
**size_bytes** | **int** |  | 
**sha256** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_upload_parts_inner import ResponseUploadPartsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseUploadPartsInner from a JSON string
response_upload_parts_inner_instance = ResponseUploadPartsInner.from_json(json)
# print the JSON string representation of the object
print(ResponseUploadPartsInner.to_json())

# convert the object into a dict
response_upload_parts_inner_dict = response_upload_parts_inner_instance.to_dict()
# create an instance of ResponseUploadPartsInner from a dict
response_upload_parts_inner_from_dict = ResponseUploadPartsInner.from_dict(response_upload_parts_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ResponseFile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**filename** | **str** |  | 
**mime_type** | **str** |  | 
**size_bytes** | **int** |  | 
**sha256** | **str** |  | 
**own_key** | **bool** |  | 
**session_id** | **str** |  | 
**origin** | **str** |  | 
**input_event_id** | **str** |  | 
**downloadable** | **bool** |  | 
**created_by** | **str** |  | 
**created_at** | **str** |  | 
**expires_at** | **str** |  | 
**export** | [**ResponseFileListDataInnerExport**](ResponseFileListDataInnerExport.md) |  | [optional] 
**var_import** | [**ResponseFileListDataInnerImport**](ResponseFileListDataInnerImport.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.response_file import ResponseFile

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseFile from a JSON string
response_file_instance = ResponseFile.from_json(json)
# print the JSON string representation of the object
print(ResponseFile.to_json())

# convert the object into a dict
response_file_dict = response_file_instance.to_dict()
# create an instance of ResponseFile from a dict
response_file_from_dict = ResponseFile.from_dict(response_file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



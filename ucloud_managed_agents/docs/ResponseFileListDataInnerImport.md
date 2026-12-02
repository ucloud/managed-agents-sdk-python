# ResponseFileListDataInnerImport


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**state** | **str** |  | 
**storage_binding_id** | **str** |  | 
**path** | **str** |  | 
**copied_bytes** | **int** |  | 
**error** | [**ResponseFileListDataInnerImportError**](ResponseFileListDataInnerImportError.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.response_file_list_data_inner_import import ResponseFileListDataInnerImport

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseFileListDataInnerImport from a JSON string
response_file_list_data_inner_import_instance = ResponseFileListDataInnerImport.from_json(json)
# print the JSON string representation of the object
print(ResponseFileListDataInnerImport.to_json())

# convert the object into a dict
response_file_list_data_inner_import_dict = response_file_list_data_inner_import_instance.to_dict()
# create an instance of ResponseFileListDataInnerImport from a dict
response_file_list_data_inner_import_from_dict = ResponseFileListDataInnerImport.from_dict(response_file_list_data_inner_import_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



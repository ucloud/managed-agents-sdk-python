# ResponseFileListDataInnerExport


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**state** | **str** |  | 
**target** | [**ResponseFileListDataInnerExportTarget**](ResponseFileListDataInnerExportTarget.md) |  | 
**error** | **str** |  | [optional] 
**exported_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_file_list_data_inner_export import ResponseFileListDataInnerExport

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseFileListDataInnerExport from a JSON string
response_file_list_data_inner_export_instance = ResponseFileListDataInnerExport.from_json(json)
# print the JSON string representation of the object
print(ResponseFileListDataInnerExport.to_json())

# convert the object into a dict
response_file_list_data_inner_export_dict = response_file_list_data_inner_export_instance.to_dict()
# create an instance of ResponseFileListDataInnerExport from a dict
response_file_list_data_inner_export_from_dict = ResponseFileListDataInnerExport.from_dict(response_file_list_data_inner_export_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# RequestFileImport


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**storage_binding_id** | **str** |  | 
**path** | **str** |  | 
**expires_in_seconds** | **int** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_file_import import RequestFileImport

# TODO update the JSON string below
json = "{}"
# create an instance of RequestFileImport from a JSON string
request_file_import_instance = RequestFileImport.from_json(json)
# print the JSON string representation of the object
print(RequestFileImport.to_json())

# convert the object into a dict
request_file_import_dict = request_file_import_instance.to_dict()
# create an instance of RequestFileImport from a dict
request_file_import_from_dict = RequestFileImport.from_dict(request_file_import_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



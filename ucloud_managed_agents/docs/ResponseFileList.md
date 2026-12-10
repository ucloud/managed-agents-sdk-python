# ResponseFileList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseFileListDataInner]**](ResponseFileListDataInner.md) |  | 
**has_more** | **bool** |  | 
**first_id** | **str** |  | 
**last_id** | **str** |  | 
**total_count** | **int** |  | 

## Example

```python
from ucloud_managed_agents.models.response_file_list import ResponseFileList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseFileList from a JSON string
response_file_list_instance = ResponseFileList.from_json(json)
# print the JSON string representation of the object
print(ResponseFileList.to_json())

# convert the object into a dict
response_file_list_dict = response_file_list_instance.to_dict()
# create an instance of ResponseFileList from a dict
response_file_list_from_dict = ResponseFileList.from_dict(response_file_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



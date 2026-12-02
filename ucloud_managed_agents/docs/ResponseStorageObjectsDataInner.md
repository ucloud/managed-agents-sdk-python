# ResponseStorageObjectsDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**path** | **str** |  | 
**size_bytes** | **int** |  | 
**modified_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_storage_objects_data_inner import ResponseStorageObjectsDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseStorageObjectsDataInner from a JSON string
response_storage_objects_data_inner_instance = ResponseStorageObjectsDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseStorageObjectsDataInner.to_json())

# convert the object into a dict
response_storage_objects_data_inner_dict = response_storage_objects_data_inner_instance.to_dict()
# create an instance of ResponseStorageObjectsDataInner from a dict
response_storage_objects_data_inner_from_dict = ResponseStorageObjectsDataInner.from_dict(response_storage_objects_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



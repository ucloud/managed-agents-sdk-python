# ResponseStorageObjects


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prefix** | **str** |  | 
**data** | [**List[ResponseStorageObjectsDataInner]**](ResponseStorageObjectsDataInner.md) |  | 
**next_page** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_storage_objects import ResponseStorageObjects

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseStorageObjects from a JSON string
response_storage_objects_instance = ResponseStorageObjects.from_json(json)
# print the JSON string representation of the object
print(ResponseStorageObjects.to_json())

# convert the object into a dict
response_storage_objects_dict = response_storage_objects_instance.to_dict()
# create an instance of ResponseStorageObjects from a dict
response_storage_objects_from_dict = ResponseStorageObjects.from_dict(response_storage_objects_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



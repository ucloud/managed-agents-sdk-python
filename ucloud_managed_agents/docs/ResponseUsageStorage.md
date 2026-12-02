# ResponseUsageStorage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key_id** | **str** |  | 
**stored_bytes** | **int** |  | 
**file_count** | **int** |  | 
**limit_bytes** | **int** |  | 
**written_bytes** | **int** |  | 
**written_files** | **int** |  | 
**buckets** | [**List[ResponseUsageStorageBucketsInner]**](ResponseUsageStorageBucketsInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_usage_storage import ResponseUsageStorage

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseUsageStorage from a JSON string
response_usage_storage_instance = ResponseUsageStorage.from_json(json)
# print the JSON string representation of the object
print(ResponseUsageStorage.to_json())

# convert the object into a dict
response_usage_storage_dict = response_usage_storage_instance.to_dict()
# create an instance of ResponseUsageStorage from a dict
response_usage_storage_from_dict = ResponseUsageStorage.from_dict(response_usage_storage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



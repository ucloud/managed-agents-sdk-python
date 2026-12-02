# ResponseUsageStorageBucketsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **str** |  | 
**written_bytes** | **int** |  | 
**written_files** | **int** |  | 

## Example

```python
from ucloud_managed_agents.models.response_usage_storage_buckets_inner import ResponseUsageStorageBucketsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseUsageStorageBucketsInner from a JSON string
response_usage_storage_buckets_inner_instance = ResponseUsageStorageBucketsInner.from_json(json)
# print the JSON string representation of the object
print(ResponseUsageStorageBucketsInner.to_json())

# convert the object into a dict
response_usage_storage_buckets_inner_dict = response_usage_storage_buckets_inner_instance.to_dict()
# create an instance of ResponseUsageStorageBucketsInner from a dict
response_usage_storage_buckets_inner_from_dict = ResponseUsageStorageBucketsInner.from_dict(response_usage_storage_buckets_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



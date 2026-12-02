# ResponseUsageBucketsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **str** |  | 
**end** | **str** |  | 
**groups** | [**List[ResponseUsageGroupsInner]**](ResponseUsageGroupsInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_usage_buckets_inner import ResponseUsageBucketsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseUsageBucketsInner from a JSON string
response_usage_buckets_inner_instance = ResponseUsageBucketsInner.from_json(json)
# print the JSON string representation of the object
print(ResponseUsageBucketsInner.to_json())

# convert the object into a dict
response_usage_buckets_inner_dict = response_usage_buckets_inner_instance.to_dict()
# create an instance of ResponseUsageBucketsInner from a dict
response_usage_buckets_inner_from_dict = ResponseUsageBucketsInner.from_dict(response_usage_buckets_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



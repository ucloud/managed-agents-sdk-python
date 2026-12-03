# ResponseUsage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**project_id** | **str** |  | 
**scope** | **str** |  | 
**var_from** | **str** |  | 
**to** | **str** |  | 
**interval** | **str** |  | 
**group_by** | **str** |  | 
**complete** | **bool** |  | 
**totals** | [**ResponseUsageTotals**](ResponseUsageTotals.md) |  | 
**groups** | [**List[ResponseUsageGroupsInner]**](ResponseUsageGroupsInner.md) |  | 
**buckets** | [**List[ResponseUsageBucketsInner]**](ResponseUsageBucketsInner.md) |  | 
**storage** | [**ResponseUsageStorage**](ResponseUsageStorage.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_usage import ResponseUsage

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseUsage from a JSON string
response_usage_instance = ResponseUsage.from_json(json)
# print the JSON string representation of the object
print(ResponseUsage.to_json())

# convert the object into a dict
response_usage_dict = response_usage_instance.to_dict()
# create an instance of ResponseUsage from a dict
response_usage_from_dict = ResponseUsage.from_dict(response_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



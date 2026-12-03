# ResponseUsageGroupsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** |  | 
**label** | **str** |  | 
**model** | [**ResponseUsageTotalsModel**](ResponseUsageTotalsModel.md) |  | 
**sandbox** | [**ResponseUsageTotalsSandbox**](ResponseUsageTotalsSandbox.md) |  | 
**sessions** | [**ResponseUsageTotalsSessions**](ResponseUsageTotalsSessions.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_usage_groups_inner import ResponseUsageGroupsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseUsageGroupsInner from a JSON string
response_usage_groups_inner_instance = ResponseUsageGroupsInner.from_json(json)
# print the JSON string representation of the object
print(ResponseUsageGroupsInner.to_json())

# convert the object into a dict
response_usage_groups_inner_dict = response_usage_groups_inner_instance.to_dict()
# create an instance of ResponseUsageGroupsInner from a dict
response_usage_groups_inner_from_dict = ResponseUsageGroupsInner.from_dict(response_usage_groups_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ResponseSessionUsage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**session_id** | **str** |  | 
**source** | **str** |  | 
**complete** | **bool** |  | 
**totals** | [**ResponseSessionUsageTotals**](ResponseSessionUsageTotals.md) |  | 
**inputs** | [**List[ResponseSessionUsageInputsInner]**](ResponseSessionUsageInputsInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_session_usage import ResponseSessionUsage

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSessionUsage from a JSON string
response_session_usage_instance = ResponseSessionUsage.from_json(json)
# print the JSON string representation of the object
print(ResponseSessionUsage.to_json())

# convert the object into a dict
response_session_usage_dict = response_session_usage_instance.to_dict()
# create an instance of ResponseSessionUsage from a dict
response_session_usage_from_dict = ResponseSessionUsage.from_dict(response_session_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ResponseUsageTotals


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | [**ResponseUsageTotalsModel**](ResponseUsageTotalsModel.md) |  | 
**sandbox** | [**ResponseUsageTotalsSandbox**](ResponseUsageTotalsSandbox.md) |  | 
**sessions** | [**ResponseUsageTotalsSessions**](ResponseUsageTotalsSessions.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_usage_totals import ResponseUsageTotals

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseUsageTotals from a JSON string
response_usage_totals_instance = ResponseUsageTotals.from_json(json)
# print the JSON string representation of the object
print(ResponseUsageTotals.to_json())

# convert the object into a dict
response_usage_totals_dict = response_usage_totals_instance.to_dict()
# create an instance of ResponseUsageTotals from a dict
response_usage_totals_from_dict = ResponseUsageTotals.from_dict(response_usage_totals_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



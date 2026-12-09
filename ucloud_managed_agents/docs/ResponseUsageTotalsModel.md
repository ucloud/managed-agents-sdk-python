# ResponseUsageTotalsModel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**input_tokens** | **int** |  | 
**output_tokens** | **int** |  | 
**cache_read_tokens** | **int** |  | 
**cache_write_tokens** | **int** |  | 
**total_tokens** | **int** |  | 
**requests** | **int** |  | 
**unknown_requests** | **int** |  | 
**in_flight_requests** | **int** |  | 

## Example

```python
from ucloud_managed_agents.models.response_usage_totals_model import ResponseUsageTotalsModel

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseUsageTotalsModel from a JSON string
response_usage_totals_model_instance = ResponseUsageTotalsModel.from_json(json)
# print the JSON string representation of the object
print(ResponseUsageTotalsModel.to_json())

# convert the object into a dict
response_usage_totals_model_dict = response_usage_totals_model_instance.to_dict()
# create an instance of ResponseUsageTotalsModel from a dict
response_usage_totals_model_from_dict = ResponseUsageTotalsModel.from_dict(response_usage_totals_model_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



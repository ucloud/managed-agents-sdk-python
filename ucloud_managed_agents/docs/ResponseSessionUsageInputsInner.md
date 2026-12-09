# ResponseSessionUsageInputsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**input_tokens** | **float** |  | 
**output_tokens** | **float** |  | 
**cache_read_tokens** | **float** |  | 
**cache_write_tokens** | **float** |  | 
**input_total_tokens** | **float** |  | 
**model_requests** | **int** |  | 
**refused_requests** | **int** |  | 
**unknown_requests** | **int** |  | 
**in_flight_requests** | **int** |  | 
**input_event_id** | **str** |  | 
**accepted_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_session_usage_inputs_inner import ResponseSessionUsageInputsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSessionUsageInputsInner from a JSON string
response_session_usage_inputs_inner_instance = ResponseSessionUsageInputsInner.from_json(json)
# print the JSON string representation of the object
print(ResponseSessionUsageInputsInner.to_json())

# convert the object into a dict
response_session_usage_inputs_inner_dict = response_session_usage_inputs_inner_instance.to_dict()
# create an instance of ResponseSessionUsageInputsInner from a dict
response_session_usage_inputs_inner_from_dict = ResponseSessionUsageInputsInner.from_dict(response_session_usage_inputs_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



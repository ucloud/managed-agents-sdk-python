# ResponseUsageTotalsSandbox


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sandbox_seconds** | **int** |  | 
**sandbox_creates** | **int** |  | 
**by_spec** | [**List[ResponseUsageTotalsSandboxBySpecInner]**](ResponseUsageTotalsSandboxBySpecInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_usage_totals_sandbox import ResponseUsageTotalsSandbox

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseUsageTotalsSandbox from a JSON string
response_usage_totals_sandbox_instance = ResponseUsageTotalsSandbox.from_json(json)
# print the JSON string representation of the object
print(ResponseUsageTotalsSandbox.to_json())

# convert the object into a dict
response_usage_totals_sandbox_dict = response_usage_totals_sandbox_instance.to_dict()
# create an instance of ResponseUsageTotalsSandbox from a dict
response_usage_totals_sandbox_from_dict = ResponseUsageTotalsSandbox.from_dict(response_usage_totals_sandbox_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ResponseTurnError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**code** | **str** |  | [optional] 
**message** | **str** |  | 
**retry_status** | [**EventSessionErrorErrorRetryStatus**](EventSessionErrorErrorRetryStatus.md) |  | 
**mcp_server_name** | **str** |  | [optional] 
**details** | **Dict[str, Optional[object]]** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.response_turn_error import ResponseTurnError

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseTurnError from a JSON string
response_turn_error_instance = ResponseTurnError.from_json(json)
# print the JSON string representation of the object
print(ResponseTurnError.to_json())

# convert the object into a dict
response_turn_error_dict = response_turn_error_instance.to_dict()
# create an instance of ResponseTurnError from a dict
response_turn_error_from_dict = ResponseTurnError.from_dict(response_turn_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



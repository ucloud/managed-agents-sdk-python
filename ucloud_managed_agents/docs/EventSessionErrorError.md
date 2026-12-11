# EventSessionErrorError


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
from ucloud_managed_agents.models.event_session_error_error import EventSessionErrorError

# TODO update the JSON string below
json = "{}"
# create an instance of EventSessionErrorError from a JSON string
event_session_error_error_instance = EventSessionErrorError.from_json(json)
# print the JSON string representation of the object
print(EventSessionErrorError.to_json())

# convert the object into a dict
event_session_error_error_dict = event_session_error_error_instance.to_dict()
# create an instance of EventSessionErrorError from a dict
event_session_error_error_from_dict = EventSessionErrorError.from_dict(event_session_error_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



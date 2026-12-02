# ResponseEventSend


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[SessionEvent]**](SessionEvent.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_event_send import ResponseEventSend

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseEventSend from a JSON string
response_event_send_instance = ResponseEventSend.from_json(json)
# print the JSON string representation of the object
print(ResponseEventSend.to_json())

# convert the object into a dict
response_event_send_dict = response_event_send_instance.to_dict()
# create an instance of ResponseEventSend from a dict
response_event_send_from_dict = ResponseEventSend.from_dict(response_event_send_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



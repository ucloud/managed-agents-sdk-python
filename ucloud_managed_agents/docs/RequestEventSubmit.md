# RequestEventSubmit


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**events** | [**List[EventInput]**](EventInput.md) |  | 

## Example

```python
from ucloud_managed_agents.models.request_event_submit import RequestEventSubmit

# TODO update the JSON string below
json = "{}"
# create an instance of RequestEventSubmit from a JSON string
request_event_submit_instance = RequestEventSubmit.from_json(json)
# print the JSON string representation of the object
print(RequestEventSubmit.to_json())

# convert the object into a dict
request_event_submit_dict = request_event_submit_instance.to_dict()
# create an instance of RequestEventSubmit from a dict
request_event_submit_from_dict = RequestEventSubmit.from_dict(request_event_submit_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



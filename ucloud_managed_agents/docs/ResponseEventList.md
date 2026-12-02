# ResponseEventList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[SessionEvent]**](SessionEvent.md) |  | 
**next_page** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_event_list import ResponseEventList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseEventList from a JSON string
response_event_list_instance = ResponseEventList.from_json(json)
# print the JSON string representation of the object
print(ResponseEventList.to_json())

# convert the object into a dict
response_event_list_dict = response_event_list_instance.to_dict()
# create an instance of ResponseEventList from a dict
response_event_list_from_dict = ResponseEventList.from_dict(response_event_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



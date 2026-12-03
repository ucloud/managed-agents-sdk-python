# ResponseTurn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**input_event_id** | **str** |  | 
**status** | **str** |  | 
**answer** | **str** |  | 
**response_event_id** | **str** |  | 
**error** | [**ResponseTurnError**](ResponseTurnError.md) |  | 
**pending_actions** | [**List[ResponseTurnPendingActionsInner]**](ResponseTurnPendingActionsInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_turn import ResponseTurn

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseTurn from a JSON string
response_turn_instance = ResponseTurn.from_json(json)
# print the JSON string representation of the object
print(ResponseTurn.to_json())

# convert the object into a dict
response_turn_dict = response_turn_instance.to_dict()
# create an instance of ResponseTurn from a dict
response_turn_from_dict = ResponseTurn.from_dict(response_turn_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



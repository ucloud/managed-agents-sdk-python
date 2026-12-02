# ResponseTurnPendingActionsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**name** | **str** |  | 
**input** | **Dict[str, Optional[object]]** |  | 

## Example

```python
from ucloud_managed_agents.models.response_turn_pending_actions_inner import ResponseTurnPendingActionsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseTurnPendingActionsInner from a JSON string
response_turn_pending_actions_inner_instance = ResponseTurnPendingActionsInner.from_json(json)
# print the JSON string representation of the object
print(ResponseTurnPendingActionsInner.to_json())

# convert the object into a dict
response_turn_pending_actions_inner_dict = response_turn_pending_actions_inner_instance.to_dict()
# create an instance of ResponseTurnPendingActionsInner from a dict
response_turn_pending_actions_inner_from_dict = ResponseTurnPendingActionsInner.from_dict(response_turn_pending_actions_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



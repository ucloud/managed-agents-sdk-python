# InputUserToolConfirmation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**tool_use_id** | **str** |  | 
**result** | **str** |  | 
**deny_message** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.input_user_tool_confirmation import InputUserToolConfirmation

# TODO update the JSON string below
json = "{}"
# create an instance of InputUserToolConfirmation from a JSON string
input_user_tool_confirmation_instance = InputUserToolConfirmation.from_json(json)
# print the JSON string representation of the object
print(InputUserToolConfirmation.to_json())

# convert the object into a dict
input_user_tool_confirmation_dict = input_user_tool_confirmation_instance.to_dict()
# create an instance of InputUserToolConfirmation from a dict
input_user_tool_confirmation_from_dict = InputUserToolConfirmation.from_dict(input_user_tool_confirmation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



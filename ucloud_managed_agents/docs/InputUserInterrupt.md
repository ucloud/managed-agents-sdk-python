# InputUserInterrupt


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**target_input_event_id** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.input_user_interrupt import InputUserInterrupt

# TODO update the JSON string below
json = "{}"
# create an instance of InputUserInterrupt from a JSON string
input_user_interrupt_instance = InputUserInterrupt.from_json(json)
# print the JSON string representation of the object
print(InputUserInterrupt.to_json())

# convert the object into a dict
input_user_interrupt_dict = input_user_interrupt_instance.to_dict()
# create an instance of InputUserInterrupt from a dict
input_user_interrupt_from_dict = InputUserInterrupt.from_dict(input_user_interrupt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



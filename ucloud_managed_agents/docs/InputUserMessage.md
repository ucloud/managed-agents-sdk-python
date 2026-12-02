# InputUserMessage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**content** | [**List[TextContent]**](TextContent.md) |  | 

## Example

```python
from ucloud_managed_agents.models.input_user_message import InputUserMessage

# TODO update the JSON string below
json = "{}"
# create an instance of InputUserMessage from a JSON string
input_user_message_instance = InputUserMessage.from_json(json)
# print the JSON string representation of the object
print(InputUserMessage.to_json())

# convert the object into a dict
input_user_message_dict = input_user_message_instance.to_dict()
# create an instance of InputUserMessage from a dict
input_user_message_from_dict = InputUserMessage.from_dict(input_user_message_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



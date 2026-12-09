# RequestSessionCreateAgentAnyOf


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**version** | **int** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_session_create_agent_any_of import RequestSessionCreateAgentAnyOf

# TODO update the JSON string below
json = "{}"
# create an instance of RequestSessionCreateAgentAnyOf from a JSON string
request_session_create_agent_any_of_instance = RequestSessionCreateAgentAnyOf.from_json(json)
# print the JSON string representation of the object
print(RequestSessionCreateAgentAnyOf.to_json())

# convert the object into a dict
request_session_create_agent_any_of_dict = request_session_create_agent_any_of_instance.to_dict()
# create an instance of RequestSessionCreateAgentAnyOf from a dict
request_session_create_agent_any_of_from_dict = RequestSessionCreateAgentAnyOf.from_dict(request_session_create_agent_any_of_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



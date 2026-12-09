# RequestSessionCreateAgent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**version** | **int** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_session_create_agent import RequestSessionCreateAgent

# TODO update the JSON string below
json = "{}"
# create an instance of RequestSessionCreateAgent from a JSON string
request_session_create_agent_instance = RequestSessionCreateAgent.from_json(json)
# print the JSON string representation of the object
print(RequestSessionCreateAgent.to_json())

# convert the object into a dict
request_session_create_agent_dict = request_session_create_agent_instance.to_dict()
# create an instance of RequestSessionCreateAgent from a dict
request_session_create_agent_from_dict = RequestSessionCreateAgent.from_dict(request_session_create_agent_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ResponseSessionObservability


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**version** | **float** |  | 
**session_id** | **str** |  | 
**server_time** | **str** |  | 
**todos** | **Dict[str, Optional[object]]** |  | 
**clock** | **Dict[str, Optional[object]]** |  | 
**session** | **Dict[str, Optional[object]]** |  | 
**inputs** | **List[Dict[str, Optional[object]]]** |  | 
**event_times** | **Dict[str, str]** |  | 

## Example

```python
from ucloud_managed_agents.models.response_session_observability import ResponseSessionObservability

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSessionObservability from a JSON string
response_session_observability_instance = ResponseSessionObservability.from_json(json)
# print the JSON string representation of the object
print(ResponseSessionObservability.to_json())

# convert the object into a dict
response_session_observability_dict = response_session_observability_instance.to_dict()
# create an instance of ResponseSessionObservability from a dict
response_session_observability_from_dict = ResponseSessionObservability.from_dict(response_session_observability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



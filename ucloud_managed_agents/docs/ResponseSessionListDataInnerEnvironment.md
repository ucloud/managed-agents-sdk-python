# ResponseSessionListDataInnerEnvironment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**generation** | **int** |  | 
**state** | **str** |  | 
**layout** | **str** |  | 
**last_error** | **str** |  | 
**last_error_details** | [**ResponseSessionListDataInnerEnvironmentLastErrorDetails**](ResponseSessionListDataInnerEnvironmentLastErrorDetails.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.response_session_list_data_inner_environment import ResponseSessionListDataInnerEnvironment

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSessionListDataInnerEnvironment from a JSON string
response_session_list_data_inner_environment_instance = ResponseSessionListDataInnerEnvironment.from_json(json)
# print the JSON string representation of the object
print(ResponseSessionListDataInnerEnvironment.to_json())

# convert the object into a dict
response_session_list_data_inner_environment_dict = response_session_list_data_inner_environment_instance.to_dict()
# create an instance of ResponseSessionListDataInnerEnvironment from a dict
response_session_list_data_inner_environment_from_dict = ResponseSessionListDataInnerEnvironment.from_dict(response_session_list_data_inner_environment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



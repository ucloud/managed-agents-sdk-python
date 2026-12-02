# ResponseSessionListDataInnerEnvironmentLastErrorDetailsInitialization


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reason** | **str** |  | 
**exit_code** | **int** |  | 
**timeout_s** | **int** |  | 
**stderr_tail** | **str** |  | 
**truncated** | **bool** |  | 

## Example

```python
from ucloud_managed_agents.models.response_session_list_data_inner_environment_last_error_details_initialization import ResponseSessionListDataInnerEnvironmentLastErrorDetailsInitialization

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSessionListDataInnerEnvironmentLastErrorDetailsInitialization from a JSON string
response_session_list_data_inner_environment_last_error_details_initialization_instance = ResponseSessionListDataInnerEnvironmentLastErrorDetailsInitialization.from_json(json)
# print the JSON string representation of the object
print(ResponseSessionListDataInnerEnvironmentLastErrorDetailsInitialization.to_json())

# convert the object into a dict
response_session_list_data_inner_environment_last_error_details_initialization_dict = response_session_list_data_inner_environment_last_error_details_initialization_instance.to_dict()
# create an instance of ResponseSessionListDataInnerEnvironmentLastErrorDetailsInitialization from a dict
response_session_list_data_inner_environment_last_error_details_initialization_from_dict = ResponseSessionListDataInnerEnvironmentLastErrorDetailsInitialization.from_dict(response_session_list_data_inner_environment_last_error_details_initialization_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



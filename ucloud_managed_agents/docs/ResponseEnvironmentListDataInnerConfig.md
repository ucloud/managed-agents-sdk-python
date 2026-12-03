# ResponseEnvironmentListDataInnerConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**layout** | **str** |  | [optional] 
**spec** | **str** |  | [optional] 
**artifact_export** | [**ResponseEnvironmentListDataInnerConfigArtifactExport**](ResponseEnvironmentListDataInnerConfigArtifactExport.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.response_environment_list_data_inner_config import ResponseEnvironmentListDataInnerConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseEnvironmentListDataInnerConfig from a JSON string
response_environment_list_data_inner_config_instance = ResponseEnvironmentListDataInnerConfig.from_json(json)
# print the JSON string representation of the object
print(ResponseEnvironmentListDataInnerConfig.to_json())

# convert the object into a dict
response_environment_list_data_inner_config_dict = response_environment_list_data_inner_config_instance.to_dict()
# create an instance of ResponseEnvironmentListDataInnerConfig from a dict
response_environment_list_data_inner_config_from_dict = ResponseEnvironmentListDataInnerConfig.from_dict(response_environment_list_data_inner_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



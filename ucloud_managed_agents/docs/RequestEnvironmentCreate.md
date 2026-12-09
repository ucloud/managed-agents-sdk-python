# RequestEnvironmentCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**base_environment_id** | **str** |  | 
**init_script** | **str** |  | [optional] [default to '']
**artifact_export** | [**RequestEnvironmentCreateArtifactExport**](RequestEnvironmentCreateArtifactExport.md) |  | [optional] 
**config** | [**RequestEnvironmentCreateConfig**](RequestEnvironmentCreateConfig.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_environment_create import RequestEnvironmentCreate

# TODO update the JSON string below
json = "{}"
# create an instance of RequestEnvironmentCreate from a JSON string
request_environment_create_instance = RequestEnvironmentCreate.from_json(json)
# print the JSON string representation of the object
print(RequestEnvironmentCreate.to_json())

# convert the object into a dict
request_environment_create_dict = request_environment_create_instance.to_dict()
# create an instance of RequestEnvironmentCreate from a dict
request_environment_create_from_dict = RequestEnvironmentCreate.from_dict(request_environment_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



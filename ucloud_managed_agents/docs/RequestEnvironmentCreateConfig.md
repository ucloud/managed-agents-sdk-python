# RequestEnvironmentCreateConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**spec** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_environment_create_config import RequestEnvironmentCreateConfig

# TODO update the JSON string below
json = "{}"
# create an instance of RequestEnvironmentCreateConfig from a JSON string
request_environment_create_config_instance = RequestEnvironmentCreateConfig.from_json(json)
# print the JSON string representation of the object
print(RequestEnvironmentCreateConfig.to_json())

# convert the object into a dict
request_environment_create_config_dict = request_environment_create_config_instance.to_dict()
# create an instance of RequestEnvironmentCreateConfig from a dict
request_environment_create_config_from_dict = RequestEnvironmentCreateConfig.from_dict(request_environment_create_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



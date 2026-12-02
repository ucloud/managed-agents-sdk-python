# RequestEnvironmentCreateArtifactExport


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**storage_binding_id** | **str** |  | 
**prefix** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_environment_create_artifact_export import RequestEnvironmentCreateArtifactExport

# TODO update the JSON string below
json = "{}"
# create an instance of RequestEnvironmentCreateArtifactExport from a JSON string
request_environment_create_artifact_export_instance = RequestEnvironmentCreateArtifactExport.from_json(json)
# print the JSON string representation of the object
print(RequestEnvironmentCreateArtifactExport.to_json())

# convert the object into a dict
request_environment_create_artifact_export_dict = request_environment_create_artifact_export_instance.to_dict()
# create an instance of RequestEnvironmentCreateArtifactExport from a dict
request_environment_create_artifact_export_from_dict = RequestEnvironmentCreateArtifactExport.from_dict(request_environment_create_artifact_export_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



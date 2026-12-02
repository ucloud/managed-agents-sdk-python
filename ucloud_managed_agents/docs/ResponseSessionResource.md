# ResponseSessionResource


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**file_id** | **str** |  | 
**mount_path** | **str** |  | 
**created_at** | **str** |  | 
**updated_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_session_resource import ResponseSessionResource

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSessionResource from a JSON string
response_session_resource_instance = ResponseSessionResource.from_json(json)
# print the JSON string representation of the object
print(ResponseSessionResource.to_json())

# convert the object into a dict
response_session_resource_dict = response_session_resource_instance.to_dict()
# create an instance of ResponseSessionResource from a dict
response_session_resource_from_dict = ResponseSessionResource.from_dict(response_session_resource_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



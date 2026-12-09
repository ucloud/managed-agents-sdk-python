# CapacityExceededSandboxes


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**resource** | **str** |  | 
**scope** | **str** |  | 
**key_id** | **str** |  | 
**active** | **int** |  | 
**limit** | **int** |  | 

## Example

```python
from ucloud_managed_agents.models.capacity_exceeded_sandboxes import CapacityExceededSandboxes

# TODO update the JSON string below
json = "{}"
# create an instance of CapacityExceededSandboxes from a JSON string
capacity_exceeded_sandboxes_instance = CapacityExceededSandboxes.from_json(json)
# print the JSON string representation of the object
print(CapacityExceededSandboxes.to_json())

# convert the object into a dict
capacity_exceeded_sandboxes_dict = capacity_exceeded_sandboxes_instance.to_dict()
# create an instance of CapacityExceededSandboxes from a dict
capacity_exceeded_sandboxes_from_dict = CapacityExceededSandboxes.from_dict(capacity_exceeded_sandboxes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# CapacityExceededExecutions

scope key | deployment; key_id is present when scope is key.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**resource** | **str** |  | 
**scope** | **str** |  | 
**key_id** | **str** |  | [optional] 
**held** | **int** |  | 
**limit** | **int** |  | 

## Example

```python
from ucloud_managed_agents.models.capacity_exceeded_executions import CapacityExceededExecutions

# TODO update the JSON string below
json = "{}"
# create an instance of CapacityExceededExecutions from a JSON string
capacity_exceeded_executions_instance = CapacityExceededExecutions.from_json(json)
# print the JSON string representation of the object
print(CapacityExceededExecutions.to_json())

# convert the object into a dict
capacity_exceeded_executions_dict = capacity_exceeded_executions_instance.to_dict()
# create an instance of CapacityExceededExecutions from a dict
capacity_exceeded_executions_from_dict = CapacityExceededExecutions.from_dict(capacity_exceeded_executions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ResponseModelListDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**display_name** | **str** |  | 
**context_window** | **int** |  | [optional] 
**max_output_tokens** | **int** |  | [optional] 
**provider** | **str** |  | [optional] 
**input_modalities** | **List[str]** |  | [optional] 
**output_modalities** | **List[str]** |  | [optional] 
**agent_types** | **List[str]** |  | [optional] 
**tool_call** | **str** |  | [optional] 
**available** | **bool** |  | [optional] 
**unavailable_reason** | **str** |  | [optional] 
**pricing** | [**List[ResponseModelListDataInnerPricingInner]**](ResponseModelListDataInnerPricingInner.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.response_model_list_data_inner import ResponseModelListDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseModelListDataInner from a JSON string
response_model_list_data_inner_instance = ResponseModelListDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseModelListDataInner.to_json())

# convert the object into a dict
response_model_list_data_inner_dict = response_model_list_data_inner_instance.to_dict()
# create an instance of ResponseModelListDataInner from a dict
response_model_list_data_inner_from_dict = ResponseModelListDataInner.from_dict(response_model_list_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



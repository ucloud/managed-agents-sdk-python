# ResponseModelListDataInnerPricingInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**condition** | **str** |  | 
**rates** | [**List[ResponseModelListDataInnerPricingInnerRatesInner]**](ResponseModelListDataInnerPricingInnerRatesInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_model_list_data_inner_pricing_inner import ResponseModelListDataInnerPricingInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseModelListDataInnerPricingInner from a JSON string
response_model_list_data_inner_pricing_inner_instance = ResponseModelListDataInnerPricingInner.from_json(json)
# print the JSON string representation of the object
print(ResponseModelListDataInnerPricingInner.to_json())

# convert the object into a dict
response_model_list_data_inner_pricing_inner_dict = response_model_list_data_inner_pricing_inner_instance.to_dict()
# create an instance of ResponseModelListDataInnerPricingInner from a dict
response_model_list_data_inner_pricing_inner_from_dict = ResponseModelListDataInnerPricingInner.from_dict(response_model_list_data_inner_pricing_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



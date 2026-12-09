# ResponseTraceLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**session_id** | **str** |  | 
**state** | **str** |  | 
**note** | **str** |  | [optional] 
**data** | [**List[ResponseTraceLinksDataInner]**](ResponseTraceLinksDataInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_trace_links import ResponseTraceLinks

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseTraceLinks from a JSON string
response_trace_links_instance = ResponseTraceLinks.from_json(json)
# print the JSON string representation of the object
print(ResponseTraceLinks.to_json())

# convert the object into a dict
response_trace_links_dict = response_trace_links_instance.to_dict()
# create an instance of ResponseTraceLinks from a dict
response_trace_links_from_dict = ResponseTraceLinks.from_dict(response_trace_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



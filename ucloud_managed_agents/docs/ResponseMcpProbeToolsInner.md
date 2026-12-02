# ResponseMcpProbeToolsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**description** | **str** |  | [optional] 
**input_schema** | **object** |  | 
**annotations** | **object** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.response_mcp_probe_tools_inner import ResponseMcpProbeToolsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseMcpProbeToolsInner from a JSON string
response_mcp_probe_tools_inner_instance = ResponseMcpProbeToolsInner.from_json(json)
# print the JSON string representation of the object
print(ResponseMcpProbeToolsInner.to_json())

# convert the object into a dict
response_mcp_probe_tools_inner_dict = response_mcp_probe_tools_inner_instance.to_dict()
# create an instance of ResponseMcpProbeToolsInner from a dict
response_mcp_probe_tools_inner_from_dict = ResponseMcpProbeToolsInner.from_dict(response_mcp_probe_tools_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



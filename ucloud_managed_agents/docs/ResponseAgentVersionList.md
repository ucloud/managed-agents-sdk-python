# ResponseAgentVersionList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseAgentListDataInner]**](ResponseAgentListDataInner.md) |  | 
**next_page** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_agent_version_list import ResponseAgentVersionList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseAgentVersionList from a JSON string
response_agent_version_list_instance = ResponseAgentVersionList.from_json(json)
# print the JSON string representation of the object
print(ResponseAgentVersionList.to_json())

# convert the object into a dict
response_agent_version_list_dict = response_agent_version_list_instance.to_dict()
# create an instance of ResponseAgentVersionList from a dict
response_agent_version_list_from_dict = ResponseAgentVersionList.from_dict(response_agent_version_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



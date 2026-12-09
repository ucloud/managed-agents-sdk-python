# ResponseGithubImportResultsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** |  | 
**status** | **str** |  | 
**skill_id** | **str** |  | [optional] 
**version** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**error_code** | **str** |  | [optional] 
**error_message** | **str** |  | [optional] 
**limit** | **object** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.response_github_import_results_inner import ResponseGithubImportResultsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseGithubImportResultsInner from a JSON string
response_github_import_results_inner_instance = ResponseGithubImportResultsInner.from_json(json)
# print the JSON string representation of the object
print(ResponseGithubImportResultsInner.to_json())

# convert the object into a dict
response_github_import_results_inner_dict = response_github_import_results_inner_instance.to_dict()
# create an instance of ResponseGithubImportResultsInner from a dict
response_github_import_results_inner_from_dict = ResponseGithubImportResultsInner.from_dict(response_github_import_results_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



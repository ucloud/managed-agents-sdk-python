# ResponseGithubImport


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**repo** | [**ResponseGithubImportRepo**](ResponseGithubImportRepo.md) |  | 
**results** | [**List[ResponseGithubImportResultsInner]**](ResponseGithubImportResultsInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_github_import import ResponseGithubImport

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseGithubImport from a JSON string
response_github_import_instance = ResponseGithubImport.from_json(json)
# print the JSON string representation of the object
print(ResponseGithubImport.to_json())

# convert the object into a dict
response_github_import_dict = response_github_import_instance.to_dict()
# create an instance of ResponseGithubImport from a dict
response_github_import_from_dict = ResponseGithubImport.from_dict(response_github_import_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



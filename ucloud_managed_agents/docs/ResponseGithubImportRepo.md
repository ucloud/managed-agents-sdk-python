# ResponseGithubImportRepo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**owner** | **str** |  | 
**repo** | **str** |  | 
**commit_sha** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_github_import_repo import ResponseGithubImportRepo

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseGithubImportRepo from a JSON string
response_github_import_repo_instance = ResponseGithubImportRepo.from_json(json)
# print the JSON string representation of the object
print(ResponseGithubImportRepo.to_json())

# convert the object into a dict
response_github_import_repo_dict = response_github_import_repo_instance.to_dict()
# create an instance of ResponseGithubImportRepo from a dict
response_github_import_repo_from_dict = ResponseGithubImportRepo.from_dict(response_github_import_repo_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



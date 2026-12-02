# RequestImportGithubSkillsApiRepo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**owner** | **str** |  | 
**repo** | **str** |  | 
**commit_sha** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.request_import_github_skills_api_repo import RequestImportGithubSkillsApiRepo

# TODO update the JSON string below
json = "{}"
# create an instance of RequestImportGithubSkillsApiRepo from a JSON string
request_import_github_skills_api_repo_instance = RequestImportGithubSkillsApiRepo.from_json(json)
# print the JSON string representation of the object
print(RequestImportGithubSkillsApiRepo.to_json())

# convert the object into a dict
request_import_github_skills_api_repo_dict = request_import_github_skills_api_repo_instance.to_dict()
# create an instance of RequestImportGithubSkillsApiRepo from a dict
request_import_github_skills_api_repo_from_dict = RequestImportGithubSkillsApiRepo.from_dict(request_import_github_skills_api_repo_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



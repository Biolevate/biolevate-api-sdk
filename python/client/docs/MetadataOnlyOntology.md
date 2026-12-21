# MetadataOnlyOntology


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**concept_id** | [**EntityId**](EntityId.md) |  | [optional]
**metas** | [**Dict[str, EliseOntologyMeta]**](EliseOntologyMeta.md) |  | [optional]
**name** | **str** |  |
**workspace_id** | **UUID** |  | [optional]

## Example

```python
from biolevate_client.models.metadata_only_ontology import MetadataOnlyOntology

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataOnlyOntology from a JSON string
metadata_only_ontology_instance = MetadataOnlyOntology.from_json(json)
# print the JSON string representation of the object
print(MetadataOnlyOntology.to_json())

# convert the object into a dict
metadata_only_ontology_dict = metadata_only_ontology_instance.to_dict()
# create an instance of MetadataOnlyOntology from a dict
metadata_only_ontology_from_dict = MetadataOnlyOntology.from_dict(metadata_only_ontology_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

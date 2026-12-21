# CollectionGroupId


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**entity_type** | **str** |  | [optional]
**id** | **UUID** |  | [optional]

## Example

```python
from biolevate_client.models.collection_group_id import CollectionGroupId

# TODO update the JSON string below
json = "{}"
# create an instance of CollectionGroupId from a JSON string
collection_group_id_instance = CollectionGroupId.from_json(json)
# print the JSON string representation of the object
print(CollectionGroupId.to_json())

# convert the object into a dict
collection_group_id_dict = collection_group_id_instance.to_dict()
# create an instance of CollectionGroupId from a dict
collection_group_id_from_dict = CollectionGroupId.from_dict(collection_group_id_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

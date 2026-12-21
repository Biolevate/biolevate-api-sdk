# DataValue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bool_list_value** | **List[bool]** |  | [optional]
**bool_value** | **bool** |  | [optional]
**date_list_value** | **List[datetime]** |  | [optional]
**date_value** | **datetime** |  | [optional]
**double_list_value** | **List[float]** |  | [optional]
**double_value** | **float** |  | [optional]
**long_list_value** | **List[int]** |  | [optional]
**long_value** | **int** |  | [optional]
**str_list_value** | **List[str]** |  | [optional]
**str_value** | **str** |  | [optional]

## Example

```python
from biolevate_client.models.data_value import DataValue

# TODO update the JSON string below
json = "{}"
# create an instance of DataValue from a JSON string
data_value_instance = DataValue.from_json(json)
# print the JSON string representation of the object
print(DataValue.to_json())

# convert the object into a dict
data_value_dict = data_value_instance.to_dict()
# create an instance of DataValue from a dict
data_value_from_dict = DataValue.from_dict(data_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)

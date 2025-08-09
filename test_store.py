from jsonschema import validate
import pytest
import schemas
import api_helpers
import random
import string

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''

@pytest.fixture
def unique_available_pet():
    unique_name = 'pet_' + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    pet_data = {
        "id": random.randint(10000, 99999),
        "name": unique_name,
        "type": "dog",
        "status": "available"
    }
    resp = api_helpers.post_api_data("/pets", pet_data)
    assert resp.status_code in (200, 201, 409)
    return pet_data

def test_patch_order_by_id(unique_available_pet):
    order_data = {"pet_id": unique_available_pet["id"]}
    order_resp = api_helpers.post_api_data("/store/order", order_data)
    assert order_resp.status_code == 201
    order = order_resp.json()
    order_id = order["id"]
    validate(instance=order, schema=schemas.order)

    patch_data = {"status": "sold"}
    patch_resp = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_data)
    assert patch_resp.status_code == 200
    resp_json = patch_resp.json()
    assert resp_json["message"] == "Order and pet status updated successfully"

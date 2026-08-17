import fastapi
from fastapi.testclient import TestClient

from unittest import TestCase
import pydantic
import pytest
from examples.simple import app, versions
from tests.fixtures import (
    EXPECTED_API_SCHEMA,
    EXPECTED_LATEST_API_SCHEMA,
    EXPECTED_V1_API_SCHEMA,
    EXPECTED_V2_API_SCHEMA,
)


class TestSimpleExample(TestCase):

    def setUp(self) -> None:
        self.maxDiff = None

    def test_simple_example(self) -> None:
        test_client = TestClient(app)

        self.assertListEqual([(1, 0), (2, 0)], versions)

        # Make sure some pages don't exist
        self.assertEqual(404, test_client.get('/redoc').status_code)
        self.assertEqual(404, test_client.get('/v1/redoc').status_code)
        self.assertEqual(404, test_client.get('/v2/redoc').status_code)
        self.assertEqual(404, test_client.get('/latest/redoc').status_code)
        self.assertEqual(404, test_client.post('/users').status_code)
        self.assertEqual(404, test_client.post('/items').status_code)
        self.assertEqual(404, test_client.get('/users').status_code)
        self.assertEqual(404, test_client.get('/items').status_code)
        self.assertEqual(404, test_client.get('/users/1').status_code)
        self.assertEqual(404, test_client.get('/items/1').status_code)
        self.assertEqual(404, test_client.get('/v2/items/1').status_code)
        self.assertEqual(404, test_client.get('/v1/versions').status_code)
        self.assertEqual(404, test_client.get('/v2/versions').status_code)
        self.assertEqual(404, test_client.get('/latest/versions').status_code)

        # versions route
        self.assertDictEqual(
            {
                'versions': [
                    {
                        'version': '1',
                        'openapi_url': '/v1/api_schema.json',
                        'swagger_url': '/v1/swagger'
                    },
                    {
                        'version': '2',
                        'openapi_url': '/v2/api_schema.json',
                        'swagger_url': '/v2/swagger',
                    }
                ]
            },
            test_client.get('/versions').json()
        )

        # v1
        self.assertDictEqual(
            {'id': 1, 'name': 'alex'},
            test_client.post('/v1/users', json={'id': 1, 'name': 'alex'}).json()
        )
        self.assertDictEqual(
            {'id': 1, 'name': 'laptop'},
            test_client.post('/v1/items', json={'id': 1, 'name': 'laptop'}).json()
        )
        self.assertListEqual(
            [{'id': 1, 'name': 'alex'}],
            test_client.get('/v1/users').json()
        )
        self.assertListEqual(
            [{'id': 1, 'name': 'laptop'}],
            test_client.get('/v1/items').json()
        )
        self.assertDictEqual(
            {'id': 1, 'name': 'alex'},
            test_client.get('/v1/users/1').json()
        )
        self.assertDictEqual(
            {'id': 1, 'name': 'laptop'},
            test_client.get('/v1/items/1').json()
        )

        # v2
        self.assertDictEqual(
            {'id': 2, 'name': 'zach', 'age': 30},
            test_client.post('/v2/users', json={'id': 2, 'name': 'zach', 'age': 30}).json()
        )
        self.assertDictEqual(
            {'id': 2, 'name': 'phone', 'cost': 10},
            test_client.post('/v2/items', json={'id': 2, 'name': 'phone', 'cost': 10}).json()
        )
        self.assertListEqual(
            [
                {'id': 2, 'name': 'zach', 'age': 30}
            ],
            test_client.get('/v2/users').json()
        )
        self.assertListEqual(
            [
                {'id': 2, 'name': 'phone', 'cost': 10}
            ],
            test_client.get('/v2/items').json()
        )
        self.assertDictEqual(
            {'id': 2, 'name': 'zach', 'age': 30},
            test_client.get('/v2/users/2').json()
        )

        # latest
        self.assertDictEqual(
            {'id': 3, 'name': 'dan', 'age': 65},
            test_client.post('/latest/users', json={'id': 3, 'name': 'dan', 'age': 65}).json()
        )
        self.assertDictEqual(
            {'id': 3, 'name': 'tv', 'cost': 1000},
            test_client.post('/latest/items', json={'id': 3, 'name': 'tv', 'cost': 1000}).json()
        )
        self.assertListEqual(
            [
                {'id': 2, 'name': 'zach', 'age': 30},
                {'id': 3, 'name': 'dan', 'age': 65}
            ],
            test_client.get('/latest/users').json()
        )
        self.assertListEqual(
            [
                {'id': 2, 'name': 'phone', 'cost': 10},
                {'id': 3, 'name': 'tv', 'cost': 1000}
            ],
            test_client.get('/latest/items').json()
        )
        self.assertDictEqual(
            {'id': 3, 'name': 'dan', 'age': 65},
            test_client.get('/latest/users/3').json()
        )

        # docs
        self.assertEqual(200, test_client.get('/swagger').status_code)
        self.assertEqual(200, test_client.get('/v1/swagger').status_code)
        self.assertEqual(200, test_client.get('/v2/swagger').status_code)
        self.assertEqual(200, test_client.get('/latest/swagger').status_code)

    @pytest.mark.skipif(
        pydantic.__version__ >= '2.11.0',
        reason='Schema for /api_schema.json only applies to pydantic < 2.11.0'
    )
    def test_api_schema_with_legacy_pydantic(self) -> None:
        test_client = TestClient(app)

        self.assertDictEqual(
            EXPECTED_API_SCHEMA,
            test_client.get('/api_schema.json').json()
        )

        self.assertDictEqual(
            EXPECTED_V1_API_SCHEMA,
            test_client.get('/v1/api_schema.json').json()
        )
        self.assertDictEqual(
            EXPECTED_V2_API_SCHEMA,
            test_client.get('/v2/api_schema.json').json()
        )
        self.assertDictEqual(
            EXPECTED_LATEST_API_SCHEMA,
            test_client.get('/latest/api_schema.json').json()
        )

    @pytest.mark.skipif(
        pydantic.__version__ < '2.11.0',
        reason='Schema for /api_schema.json only applies to pydantic >= 2.11.0'
    )
    def test_api_schema_with_stable_pydantic(self) -> None:
        test_client = TestClient(app)

        # added 'additionalProperties': True in the /versions API
        version_response = (
            EXPECTED_API_SCHEMA['paths']['/versions']['get']['responses']
            ['200']['content']['application/json']
        )
        version_response['schema'] = {
            'additionalProperties': True,
            **version_response['schema']
        }

        if fastapi.__version__ >= '0.128.1':
            # update ValidationError schema to include input and ctx properties
            extra_properties = {
                'input': {'title': 'Input'},
                'ctx': {'type': 'object', 'title': 'Context'}
            }
            for schema in (
                EXPECTED_API_SCHEMA, EXPECTED_V1_API_SCHEMA,
                EXPECTED_V2_API_SCHEMA, EXPECTED_LATEST_API_SCHEMA
            ):
                schema['components']['schemas']['ValidationError'][
                    'properties'
                ].update(extra_properties)

        # openapi
        self.assertDictEqual(
            EXPECTED_API_SCHEMA,
            test_client.get('/api_schema.json').json()
        )

        self.assertDictEqual(
            EXPECTED_V1_API_SCHEMA,
            test_client.get('/v1/api_schema.json').json()
        )
        self.assertDictEqual(
            EXPECTED_V2_API_SCHEMA,
            test_client.get('/v2/api_schema.json').json()
        )
        self.assertDictEqual(
            EXPECTED_LATEST_API_SCHEMA,
            test_client.get('/latest/api_schema.json').json()
        )

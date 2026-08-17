import pydantic
from fastapi.testclient import TestClient

from unittest import TestCase
from examples.with_root_path import app, versions
import fastapi

from tests.fixtures import EXPECTED_ROOT_PATH_V1_API_SCHEMA, \
    EXPECTED_ROOT_PATH_API_SCHEMA, EXPECTED_ROOT_PATH_V2_API_SCHEMA, \
    EXPECTED_ROOT_PATH_LATEST_API_SCHEMA


class TestWitRootPathExample(TestCase):

    def setUp(self) -> None:
        self.maxDiff = None

    def test_with_root_path_example(self) -> None:
        test_client = TestClient(app)

        self.assertListEqual([(1, 0), (2, 0)], versions)

        # versions route
        self.assertDictEqual(
            {
                'versions': [
                    {
                        'version': '1',
                        'openapi_url': '/api/v1/api_schema.json',
                        'swagger_url': '/api/v1/swagger'
                    },
                    {
                        'version': '2',
                        'openapi_url': '/api/v2/api_schema.json',
                        'swagger_url': '/api/v2/swagger',
                    }
                ]
            },
            test_client.get('/versions').json()
        )

        self.assertEqual('"Okv1"', test_client.get('/v1/status').text)
        self.assertEqual('"Okv2"', test_client.get('/v2/status').text)
        self.assertEqual('"Okv2"', test_client.get('/latest/status').text)

        # docs
        self.assertEqual(200, test_client.get('/swagger').status_code)
        self.assertEqual(200, test_client.get('/v1/swagger').status_code)
        self.assertEqual(200, test_client.get('/v2/swagger').status_code)
        self.assertEqual(200, test_client.get('/latest/swagger').status_code)

        if pydantic.__version__ >= '2.11.0':
            # added 'additionalProperties': True in the /versions API
            EXPECTED_ROOT_PATH_API_SCHEMA['paths']['/versions']['get']['responses']['200'][
                'content'
            ]['application/json']['schema']['additionalProperties'] = True

        self.assertDictEqual(
            EXPECTED_ROOT_PATH_API_SCHEMA,
            test_client.get('/api/api_schema.json').json()
        )

        if fastapi.__version__ >= '0.132.1':
            del EXPECTED_ROOT_PATH_V1_API_SCHEMA['servers']

        self.assertDictEqual(
            EXPECTED_ROOT_PATH_V1_API_SCHEMA,
            test_client.get('/v1/api_schema.json').json()
        )

        if fastapi.__version__ >= '0.132.1':
            del EXPECTED_ROOT_PATH_V2_API_SCHEMA['servers']

        self.assertDictEqual(
            EXPECTED_ROOT_PATH_V2_API_SCHEMA,
            test_client.get('/v2/api_schema.json').json()
        )

        if fastapi.__version__ >= '0.132.1':
            del EXPECTED_ROOT_PATH_LATEST_API_SCHEMA['servers']
        self.assertDictEqual(
            EXPECTED_ROOT_PATH_LATEST_API_SCHEMA,
            test_client.get('/latest/api_schema.json').json()
        )

from typing import Any, Dict

# Fixture data for tests/test_simple.py::TestSimpleExample.test_simple_example
EXPECTED_API_SCHEMA: Dict[str, Any] = {
    'openapi': '3.1.0',
    'info': {
        'title': 'test',
        'description': 'Simple example of FastAPI Versionizer.',
        'termsOfService': 'https://github.com/alexschimpf/fastapi-versionizer',
        'version': '0.1.0'
    },
    'paths': {
        '/v1/items': {
            'get': {
                'tags': [
                    'Items'
                ],
                'summary': 'Get Items',
                'operationId': 'get_items_v1_items_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'items': {
                                        '$ref': '#/components/schemas/Item'
                                    },
                                    'type': 'array',
                                    'title': 'Response Get Items V1 Items Get'
                                }
                            }
                        }
                    }
                },
                'deprecated': True
            },
            'post': {
                'tags': [
                    'Items'
                ],
                'summary': 'Create Item',
                'operationId': 'create_item_v1_items_post',
                'requestBody': {
                    'content': {
                        'application/json': {
                            'schema': {
                                '$ref': '#/components/schemas/Item'
                            }
                        }
                    },
                    'required': True
                },
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/Item'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                },
                'deprecated': True
            }
        },
        '/v1/items/{item_id}': {
            'get': {
                'tags': [
                    'Items'
                ],
                'summary': 'Get Item',
                'operationId': 'get_item_v1_items__item_id__get',
                'deprecated': True,
                'parameters': [
                    {
                        'name': 'item_id',
                        'in': 'path',
                        'required': True,
                        'schema': {
                            'type': 'integer',
                            'title': 'Item Id'
                        }
                    }
                ],
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/Item'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/v1/status': {
            'get': {
                'tags': [
                    'Status'
                ],
                'summary': 'Get Status',
                'operationId': 'get_status_v1_status_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'string',
                                    'title': 'Response Get Status V1 Status Get'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/v1/users': {
            'get': {
                'tags': [
                    'Users'
                ],
                'summary': 'Get Users',
                'operationId': 'get_users_v1_users_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'items': {
                                        '$ref': '#/components/schemas/User'
                                    },
                                    'type': 'array',
                                    'title': 'Response Get Users V1 Users Get'
                                }
                            }
                        }
                    }
                },
                'deprecated': True
            },
            'post': {
                'tags': [
                    'Users'
                ],
                'summary': 'Create User',
                'operationId': 'create_user_v1_users_post',
                'requestBody': {
                    'content': {
                        'application/json': {
                            'schema': {
                                '$ref': '#/components/schemas/User'
                            }
                        }
                    },
                    'required': True
                },
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/User'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                },
                'deprecated': True
            }
        },
        '/v1/users/{user_id}': {
            'get': {
                'tags': [
                    'Users'
                ],
                'summary': 'Get User',
                'operationId': 'get_user_v1_users__user_id__get',
                'deprecated': True,
                'parameters': [
                    {
                        'name': 'user_id',
                        'in': 'path',
                        'required': True,
                        'schema': {
                            'type': 'integer',
                            'title': 'User Id'
                        }
                    }
                ],
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/User'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/v2/items': {
            'get': {
                'tags': [
                    'Items'
                ],
                'summary': 'Get Items V2',
                'operationId': 'get_items_v2_v2_items_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'items': {
                                        '$ref': '#/components/schemas/ItemV2'
                                    },
                                    'type': 'array',
                                    'title': 'Response Get Items V2 V2 Items Get'
                                }
                            }
                        }
                    }
                }
            },
            'post': {
                'tags': [
                    'Items'
                ],
                'summary': 'Create Item V2',
                'operationId': 'create_item_v2_v2_items_post',
                'requestBody': {
                    'content': {
                        'application/json': {
                            'schema': {
                                '$ref': '#/components/schemas/ItemV2'
                            }
                        }
                    },
                    'required': True
                },
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/ItemV2'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/v2/status': {
            'get': {
                'tags': [
                    'Status'
                ],
                'summary': 'Get Status',
                'operationId': 'get_status_v2_status_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'string',
                                    'title': 'Response Get Status V2 Status Get'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/v2/users': {
            'get': {
                'tags': [
                    'Users'
                ],
                'summary': 'Get Users V2',
                'operationId': 'get_users_v2_v2_users_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'items': {
                                        '$ref': '#/components/schemas/UserV2'
                                    },
                                    'type': 'array',
                                    'title': 'Response Get Users V2 V2 Users Get'
                                }
                            }
                        }
                    }
                }
            },
            'post': {
                'tags': [
                    'Users'
                ],
                'summary': 'Create User V2',
                'operationId': 'create_user_v2_v2_users_post',
                'requestBody': {
                    'content': {
                        'application/json': {
                            'schema': {
                                '$ref': '#/components/schemas/UserV2'
                            }
                        }
                    },
                    'required': True
                },
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/UserV2'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/v2/users/{user_id}': {
            'get': {
                'tags': [
                    'Users'
                ],
                'summary': 'Get User V2',
                'operationId': 'get_user_v2_v2_users__user_id__get',
                'parameters': [
                    {
                        'name': 'user_id',
                        'in': 'path',
                        'required': True,
                        'schema': {
                            'type': 'integer',
                            'title': 'User Id'
                        }
                    }
                ],
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/UserV2'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/latest/items': {
            'get': {
                'tags': [
                    'Items'
                ],
                'summary': 'Get Items V2',
                'operationId': 'get_items_v2_latest_items_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'items': {
                                        '$ref': '#/components/schemas/ItemV2'
                                    },
                                    'type': 'array',
                                    'title': 'Response Get Items V2 Latest Items Get'
                                }
                            }
                        }
                    }
                }
            },
            'post': {
                'tags': [
                    'Items'
                ],
                'summary': 'Create Item V2',
                'operationId': 'create_item_v2_latest_items_post',
                'requestBody': {
                    'content': {
                        'application/json': {
                            'schema': {
                                '$ref': '#/components/schemas/ItemV2'
                            }
                        }
                    },
                    'required': True
                },
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/ItemV2'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/latest/status': {
            'get': {
                'tags': [
                    'Status'
                ],
                'summary': 'Get Status',
                'operationId': 'get_status_latest_status_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'string',
                                    'title': 'Response Get Status Latest Status Get'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/latest/users': {
            'get': {
                'tags': [
                    'Users'
                ],
                'summary': 'Get Users V2',
                'operationId': 'get_users_v2_latest_users_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'items': {
                                        '$ref': '#/components/schemas/UserV2'
                                    },
                                    'type': 'array',
                                    'title': 'Response Get Users V2 Latest Users Get'
                                }
                            }
                        }
                    }
                }
            },
            'post': {
                'tags': [
                    'Users'
                ],
                'summary': 'Create User V2',
                'operationId': 'create_user_v2_latest_users_post',
                'requestBody': {
                    'content': {
                        'application/json': {
                            'schema': {
                                '$ref': '#/components/schemas/UserV2'
                            }
                        }
                    },
                    'required': True
                },
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/UserV2'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/latest/users/{user_id}': {
            'get': {
                'tags': [
                    'Users'
                ],
                'summary': 'Get User V2',
                'operationId': 'get_user_v2_latest_users__user_id__get',
                'parameters': [
                    {
                        'name': 'user_id',
                        'in': 'path',
                        'required': True,
                        'schema': {
                            'type': 'integer',
                            'title': 'User Id'
                        }
                    }
                ],
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/UserV2'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/versions': {
            'get': {
                'tags': [
                    'Versions'
                ],
                'summary': 'Get Versions',
                'operationId': 'get_versions_versions_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'object',
                                    'title': 'Response Get Versions Versions Get'
                                }
                            }
                        }
                    }
                }
            }
        }
    },
    'components': {
        'schemas': {
            'HTTPValidationError': {
                'properties': {
                    'detail': {
                        'items': {
                            '$ref': '#/components/schemas/ValidationError'
                        },
                        'type': 'array',
                        'title': 'Detail'
                    }
                },
                'type': 'object',
                'title': 'HTTPValidationError'
            },
            'Item': {
                'properties': {
                    'id': {
                        'type': 'integer',
                        'title': 'Id'
                    },
                    'name': {
                        'type': 'string',
                        'title': 'Name'
                    }
                },
                'type': 'object',
                'required': [
                    'id',
                    'name'
                ],
                'title': 'Item'
            },
            'ItemV2': {
                'properties': {
                    'id': {
                        'type': 'integer',
                        'title': 'Id'
                    },
                    'name': {
                        'type': 'string',
                        'title': 'Name'
                    },
                    'cost': {
                        'type': 'integer',
                        'title': 'Cost'
                    }
                },
                'type': 'object',
                'required': [
                    'id',
                    'name',
                    'cost'
                ],
                'title': 'ItemV2'
            },
            'User': {
                'properties': {
                    'id': {
                        'type': 'integer',
                        'title': 'Id'
                    },
                    'name': {
                        'type': 'string',
                        'title': 'Name'
                    }
                },
                'type': 'object',
                'required': [
                    'id',
                    'name'
                ],
                'title': 'User'
            },
            'UserV2': {
                'properties': {
                    'id': {
                        'type': 'integer',
                        'title': 'Id'
                    },
                    'name': {
                        'type': 'string',
                        'title': 'Name'
                    },
                    'age': {
                        'type': 'integer',
                        'title': 'Age'
                    }
                },
                'type': 'object',
                'required': [
                    'id',
                    'name',
                    'age'
                ],
                'title': 'UserV2'
            },
            'ValidationError': {
                'properties': {
                    'loc': {
                        'items': {
                            'anyOf': [
                                {
                                    'type': 'string'
                                },
                                {
                                    'type': 'integer'
                                }
                            ]
                        },
                        'type': 'array',
                        'title': 'Location'
                    },
                    'msg': {
                        'type': 'string',
                        'title': 'Message'
                    },
                    'type': {
                        'type': 'string',
                        'title': 'Error Type'
                    }
                },
                'type': 'object',
                'required': [
                    'loc',
                    'msg',
                    'type'
                ],
                'title': 'ValidationError'
            }
        }
    }
}

# Expected OpenAPI schema returned by /v1/api_schema.json.
EXPECTED_V1_API_SCHEMA: Dict[str, Any] = {
    'openapi': '3.1.0',
    'info': {
        'title': 'test - v1',
        'description': 'Simple example of FastAPI Versionizer.',
        'termsOfService': 'https://github.com/alexschimpf/fastapi-versionizer',
        'version': 'v1'
    },
    'paths': {
        '/v1/items': {
            'get': {
                'tags': [
                    'Items'
                ],
                'summary': 'Get Items',
                'operationId': 'get_items_v1_items_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'items': {
                                        '$ref': '#/components/schemas/Item'
                                    },
                                    'type': 'array',
                                    'title': 'Response Get Items V1 Items Get'
                                }
                            }
                        }
                    }
                },
                'deprecated': True
            },
            'post': {
                'tags': [
                    'Items'
                ],
                'summary': 'Create Item',
                'operationId': 'create_item_v1_items_post',
                'requestBody': {
                    'content': {
                        'application/json': {
                            'schema': {
                                '$ref': '#/components/schemas/Item'
                            }
                        }
                    },
                    'required': True
                },
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/Item'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                },
                'deprecated': True
            }
        },
        '/v1/items/{item_id}': {
            'get': {
                'tags': [
                    'Items'
                ],
                'summary': 'Get Item',
                'operationId': 'get_item_v1_items__item_id__get',
                'deprecated': True,
                'parameters': [
                    {
                        'name': 'item_id',
                        'in': 'path',
                        'required': True,
                        'schema': {
                            'type': 'integer',
                            'title': 'Item Id'
                        }
                    }
                ],
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/Item'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/v1/status': {
            'get': {
                'tags': [
                    'Status'
                ],
                'summary': 'Get Status',
                'operationId': 'get_status_v1_status_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'string',
                                    'title': 'Response Get Status V1 Status Get'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/v1/users': {
            'get': {
                'tags': [
                    'Users'
                ],
                'summary': 'Get Users',
                'operationId': 'get_users_v1_users_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'items': {
                                        '$ref': '#/components/schemas/User'
                                    },
                                    'type': 'array',
                                    'title': 'Response Get Users V1 Users Get'
                                }
                            }
                        }
                    }
                },
                'deprecated': True
            },
            'post': {
                'tags': [
                    'Users'
                ],
                'summary': 'Create User',
                'operationId': 'create_user_v1_users_post',
                'requestBody': {
                    'content': {
                        'application/json': {
                            'schema': {
                                '$ref': '#/components/schemas/User'
                            }
                        }
                    },
                    'required': True
                },
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/User'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                },
                'deprecated': True
            }
        },
        '/v1/users/{user_id}': {
            'get': {
                'tags': [
                    'Users'
                ],
                'summary': 'Get User',
                'operationId': 'get_user_v1_users__user_id__get',
                'deprecated': True,
                'parameters': [
                    {
                        'name': 'user_id',
                        'in': 'path',
                        'required': True,
                        'schema': {
                            'type': 'integer',
                            'title': 'User Id'
                        }
                    }
                ],
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/User'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        }
    },
    'components': {
        'schemas': {
            'HTTPValidationError': {
                'properties': {
                    'detail': {
                        'items': {
                            '$ref': '#/components/schemas/ValidationError'
                        },
                        'type': 'array',
                        'title': 'Detail'
                    }
                },
                'type': 'object',
                'title': 'HTTPValidationError'
            },
            'Item': {
                'properties': {
                    'id': {
                        'type': 'integer',
                        'title': 'Id'
                    },
                    'name': {
                        'type': 'string',
                        'title': 'Name'
                    }
                },
                'type': 'object',
                'required': [
                    'id',
                    'name'
                ],
                'title': 'Item'
            },
            'User': {
                'properties': {
                    'id': {
                        'type': 'integer',
                        'title': 'Id'
                    },
                    'name': {
                        'type': 'string',
                        'title': 'Name'
                    }
                },
                'type': 'object',
                'required': [
                    'id',
                    'name'
                ],
                'title': 'User'
            },
            'ValidationError': {
                'properties': {
                    'loc': {
                        'items': {
                            'anyOf': [
                                {
                                    'type': 'string'
                                },
                                {
                                    'type': 'integer'
                                }
                            ]
                        },
                        'type': 'array',
                        'title': 'Location'
                    },
                    'msg': {
                        'type': 'string',
                        'title': 'Message'
                    },
                    'type': {
                        'type': 'string',
                        'title': 'Error Type'
                    }
                },
                'type': 'object',
                'required': [
                    'loc',
                    'msg',
                    'type'
                ],
                'title': 'ValidationError'
            }
        }
    }
}

# Expected OpenAPI schema returned by /v2/api_schema.json.
EXPECTED_V2_API_SCHEMA: Dict[str, Any] = {
    'openapi': '3.1.0',
    'info': {
        'title': 'test - v2',
        'description': 'Simple example of FastAPI Versionizer.',
        'termsOfService': 'https://github.com/alexschimpf/fastapi-versionizer',
        'version': 'v2'
    },
    'paths': {
        '/v2/items': {
            'get': {
                'tags': [
                    'Items'
                ],
                'summary': 'Get Items V2',
                'operationId': 'get_items_v2_v2_items_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'items': {
                                        '$ref': '#/components/schemas/ItemV2'
                                    },
                                    'type': 'array',
                                    'title': 'Response Get Items V2 V2 Items Get'
                                }
                            }
                        }
                    }
                }
            },
            'post': {
                'tags': [
                    'Items'
                ],
                'summary': 'Create Item V2',
                'operationId': 'create_item_v2_v2_items_post',
                'requestBody': {
                    'content': {
                        'application/json': {
                            'schema': {
                                '$ref': '#/components/schemas/ItemV2'
                            }
                        }
                    },
                    'required': True
                },
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/ItemV2'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/v2/status': {
            'get': {
                'tags': [
                    'Status'
                ],
                'summary': 'Get Status',
                'operationId': 'get_status_v2_status_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'string',
                                    'title': 'Response Get Status V2 Status Get'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/v2/users': {
            'get': {
                'tags': [
                    'Users'
                ],
                'summary': 'Get Users V2',
                'operationId': 'get_users_v2_v2_users_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'items': {
                                        '$ref': '#/components/schemas/UserV2'
                                    },
                                    'type': 'array',
                                    'title': 'Response Get Users V2 V2 Users Get'
                                }
                            }
                        }
                    }
                }
            },
            'post': {
                'tags': [
                    'Users'
                ],
                'summary': 'Create User V2',
                'operationId': 'create_user_v2_v2_users_post',
                'requestBody': {
                    'content': {
                        'application/json': {
                            'schema': {
                                '$ref': '#/components/schemas/UserV2'
                            }
                        }
                    },
                    'required': True
                },
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/UserV2'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/v2/users/{user_id}': {
            'get': {
                'tags': [
                    'Users'
                ],
                'summary': 'Get User V2',
                'operationId': 'get_user_v2_v2_users__user_id__get',
                'parameters': [
                    {
                        'name': 'user_id',
                        'in': 'path',
                        'required': True,
                        'schema': {
                            'type': 'integer',
                            'title': 'User Id'
                        }
                    }
                ],
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/UserV2'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        }
    },
    'components': {
        'schemas': {
            'HTTPValidationError': {
                'properties': {
                    'detail': {
                        'items': {
                            '$ref': '#/components/schemas/ValidationError'
                        },
                        'type': 'array',
                        'title': 'Detail'
                    }
                },
                'type': 'object',
                'title': 'HTTPValidationError'
            },
            'ItemV2': {
                'properties': {
                    'id': {
                        'type': 'integer',
                        'title': 'Id'
                    },
                    'name': {
                        'type': 'string',
                        'title': 'Name'
                    },
                    'cost': {
                        'type': 'integer',
                        'title': 'Cost'
                    }
                },
                'type': 'object',
                'required': [
                    'id',
                    'name',
                    'cost'
                ],
                'title': 'ItemV2'
            },
            'UserV2': {
                'properties': {
                    'id': {
                        'type': 'integer',
                        'title': 'Id'
                    },
                    'name': {
                        'type': 'string',
                        'title': 'Name'
                    },
                    'age': {
                        'type': 'integer',
                        'title': 'Age'
                    }
                },
                'type': 'object',
                'required': [
                    'id',
                    'name',
                    'age'
                ],
                'title': 'UserV2'
            },
            'ValidationError': {
                'properties': {
                    'loc': {
                        'items': {
                            'anyOf': [
                                {
                                    'type': 'string'
                                },
                                {
                                    'type': 'integer'
                                }
                            ]
                        },
                        'type': 'array',
                        'title': 'Location'
                    },
                    'msg': {
                        'type': 'string',
                        'title': 'Message'
                    },
                    'type': {
                        'type': 'string',
                        'title': 'Error Type'
                    }
                },
                'type': 'object',
                'required': [
                    'loc',
                    'msg',
                    'type'
                ],
                'title': 'ValidationError'
            }
        }
    }
}

# Expected OpenAPI schema returned by /latest/api_schema.json.
EXPECTED_LATEST_API_SCHEMA: Dict[str, Any] = {
    'openapi': '3.1.0',
    'info': {
        'title': 'test - v2',
        'description': 'Simple example of FastAPI Versionizer.',
        'termsOfService': 'https://github.com/alexschimpf/fastapi-versionizer',
        'version': 'v2'
    },
    'paths': {
        '/latest/items': {
            'get': {
                'tags': [
                    'Items'
                ],
                'summary': 'Get Items V2',
                'operationId': 'get_items_v2_latest_items_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'items': {
                                        '$ref': '#/components/schemas/ItemV2'
                                    },
                                    'type': 'array',
                                    'title': 'Response Get Items V2 Latest Items Get'
                                }
                            }
                        }
                    }
                }
            },
            'post': {
                'tags': [
                    'Items'
                ],
                'summary': 'Create Item V2',
                'operationId': 'create_item_v2_latest_items_post',
                'requestBody': {
                    'content': {
                        'application/json': {
                            'schema': {
                                '$ref': '#/components/schemas/ItemV2'
                            }
                        }
                    },
                    'required': True
                },
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/ItemV2'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/latest/status': {
            'get': {
                'tags': [
                    'Status'
                ],
                'summary': 'Get Status',
                'operationId': 'get_status_latest_status_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'string',
                                    'title': 'Response Get Status Latest Status Get'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/latest/users': {
            'get': {
                'tags': [
                    'Users'
                ],
                'summary': 'Get Users V2',
                'operationId': 'get_users_v2_latest_users_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'items': {
                                        '$ref': '#/components/schemas/UserV2'
                                    },
                                    'type': 'array',
                                    'title': 'Response Get Users V2 Latest Users Get'
                                }
                            }
                        }
                    }
                }
            },
            'post': {
                'tags': [
                    'Users'
                ],
                'summary': 'Create User V2',
                'operationId': 'create_user_v2_latest_users_post',
                'requestBody': {
                    'content': {
                        'application/json': {
                            'schema': {
                                '$ref': '#/components/schemas/UserV2'
                            }
                        }
                    },
                    'required': True
                },
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/UserV2'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/latest/users/{user_id}': {
            'get': {
                'tags': [
                    'Users'
                ],
                'summary': 'Get User V2',
                'operationId': 'get_user_v2_latest_users__user_id__get',
                'parameters': [
                    {
                        'name': 'user_id',
                        'in': 'path',
                        'required': True,
                        'schema': {
                            'type': 'integer',
                            'title': 'User Id'
                        }
                    }
                ],
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/UserV2'
                                }
                            }
                        }
                    },
                    '422': {
                        'description': 'Validation Error',
                        'content': {
                            'application/json': {
                                'schema': {
                                    '$ref': '#/components/schemas/HTTPValidationError'
                                }
                            }
                        }
                    }
                }
            }
        }
    },
    'components': {
        'schemas': {
            'HTTPValidationError': {
                'properties': {
                    'detail': {
                        'items': {
                            '$ref': '#/components/schemas/ValidationError'
                        },
                        'type': 'array',
                        'title': 'Detail'
                    }
                },
                'type': 'object',
                'title': 'HTTPValidationError'
            },
            'ItemV2': {
                'properties': {
                    'id': {
                        'type': 'integer',
                        'title': 'Id'
                    },
                    'name': {
                        'type': 'string',
                        'title': 'Name'
                    },
                    'cost': {
                        'type': 'integer',
                        'title': 'Cost'
                    }
                },
                'type': 'object',
                'required': [
                    'id',
                    'name',
                    'cost'
                ],
                'title': 'ItemV2'
            },
            'UserV2': {
                'properties': {
                    'id': {
                        'type': 'integer',
                        'title': 'Id'
                    },
                    'name': {
                        'type': 'string',
                        'title': 'Name'
                    },
                    'age': {
                        'type': 'integer',
                        'title': 'Age'
                    }
                },
                'type': 'object',
                'required': [
                    'id',
                    'name',
                    'age'
                ],
                'title': 'UserV2'
            },
            'ValidationError': {
                'properties': {
                    'loc': {
                        'items': {
                            'anyOf': [
                                {
                                    'type': 'string'
                                },
                                {
                                    'type': 'integer'
                                }
                            ]
                        },
                        'type': 'array',
                        'title': 'Location'
                    },
                    'msg': {
                        'type': 'string',
                        'title': 'Message'
                    },
                    'type': {
                        'type': 'string',
                        'title': 'Error Type'
                    }
                },
                'type': 'object',
                'required': [
                    'loc',
                    'msg',
                    'type'
                ],
                'title': 'ValidationError'
            }
        }
    }
}

# Fixture data for tests/test_with_root_path.py::TestWitRootPathExample.test_with_root_path_example
EXPECTED_ROOT_PATH_API_SCHEMA: Dict[str, Any] = {
    'openapi': '3.1.0',
    'info': {
        'title': 'test',
        'version': '0.1.0'
    },
    'servers': [
        {
            'url': '/api'
        }
    ],
    'paths': {
        '/v1/status': {
            'get': {
                'tags': [
                    'Status'
                ],
                'summary': 'Get Status V1',
                'operationId': 'get_status_v1_v1_status_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'string',
                                    'title': 'Response Get Status V1 V1 Status Get'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/v2/status': {
            'get': {
                'tags': [
                    'Status'
                ],
                'summary': 'Get Status V2',
                'operationId': 'get_status_v2_v2_status_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'string',
                                    'title': 'Response Get Status V2 V2 Status Get'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/latest/status': {
            'get': {
                'tags': [
                    'Status'
                ],
                'summary': 'Get Status V2',
                'operationId': 'get_status_v2_latest_status_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'string',
                                    'title': 'Response Get Status V2 Latest Status Get'
                                }
                            }
                        }
                    }
                }
            }
        },
        '/versions': {
            'get': {
                'tags': [
                    'Versions'
                ],
                'summary': 'Get Versions',
                'operationId': 'get_versions_versions_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'object',
                                    'title': 'Response Get Versions Versions Get'
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}
EXPECTED_ROOT_PATH_LATEST_API_SCHEMA = {
    'openapi': '3.1.0',
    'info': {
        'title': 'test - v2',
        'version': 'v2'
    },
    'servers': [
        {
            'url': '/api'
        }
    ],
    'paths': {
        '/latest/status': {
            'get': {
                'tags': [
                    'Status'
                ],
                'summary': 'Get Status V2',
                'operationId': 'get_status_v2_latest_status_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'string',
                                    'title': 'Response Get Status V2 Latest Status Get'
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}
EXPECTED_ROOT_PATH_V1_API_SCHEMA = {
    'openapi': '3.1.0',
    'info': {
        'title': 'test - v1',
        'version': 'v1'
    },
    'servers': [
        {
            'url': '/api'
        }
    ],
    'paths': {
        '/v1/status': {
            'get': {
                'tags': [
                    'Status'
                ],
                'summary': 'Get Status V1',
                'operationId': 'get_status_v1_v1_status_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'string',
                                    'title': 'Response Get Status V1 V1 Status Get'
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}
EXPECTED_ROOT_PATH_V2_API_SCHEMA = {
    'openapi': '3.1.0',
    'info': {
        'title': 'test - v2',
        'version': 'v2'
    },
    'servers': [
        {
            'url': '/api'
        }
    ],
    'paths': {
        '/v2/status': {
            'get': {
                'tags': [
                    'Status'
                ],
                'summary': 'Get Status V2',
                'operationId': 'get_status_v2_v2_status_get',
                'responses': {
                    '200': {
                        'description': 'Successful Response',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'string',
                                    'title': 'Response Get Status V2 V2 Status Get'
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

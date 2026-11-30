# hyperledger-py

This repository preserves the Python client for Hyperledger Fabric v0.6. Development moved to [Hyperledger Fabric SDK for Python](https://github.com/hyperledger/fabric-sdk-py). Its [README](https://github.com/hyperledger/fabric-sdk-py#readme) describes support primarily for Fabric 1.4.x.

The original [REST branch](https://github.com/yeasy/hyperledger-py/tree/restful) and [gRPC branch](https://github.com/yeasy/hyperledger-py/tree/grpc) are available for historical reference.

The REST client called the [Fabric v0.6 API](https://github.com/hyperledger/fabric/tree/v0.6.1-preview/docs/API). For example:

```python
>>> from hyperledger.client import Client
>>> c = Client(base_url="http://127.0.0.1:7050")
>>> c.peer_list()
{u'peers': [{u'type': 1, u'ID': {u'name': u'vp1'}, u'address': u'172.17.0.2:7051'}, {u'type': 1, u'ID': {u'name': u'vp2'}, u'address': u'172.17.0.3:7051'}]}
```

If you want a quick start with a hyperledger cluster without any local 
configuration and vagrant setup, please use this 
[compose-file](https://github.com/yeasy/docker-compose-files#hyperledger).

## Historical installation

The original REST client was published on PyPI as `hyperledger`.

```sh
$ pip install hyperledger --upgrade
```

To inspect the original source, clone this repository.
```sh
$ git clone https://github.com/yeasy/hyperledger-py.git
$ cd hyperledger-py
$ pip install -r requirements.txt
$ python setup.py install
```

## Change Logs
See [change log](docs/change_log.md).

## Documentation
The source is available in the [docs](docs) directory.

* [API Usage](docs/api.md)

## Testing
All testing code is under [tests](tests) directory.

After installation, you can run a quick full-functional testing (deploy,
invoke, query chaincode, etc.) with your hyperledger cluster by

```python
$ python tests/function_test.py HYPERLEDGER_API_URL
```

## Contribution
Please see [Contribution Instruction](docs/contribution.md).

## Acknowledgement

This work is highly inspired by the following projects:

 * [Hyperledger](https://github.com/hyperledger/hyperledger)
 * [requests](https://pypi.python.org/pypi/requests)
 * [docker-py](https://github.com/docker/docker-py)

## License

This work is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE) for full license text.

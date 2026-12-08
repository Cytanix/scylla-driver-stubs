from _typeshed import Incomplete

__all__ = ['get_cloud_config']

class CloudConfig:
    username: Incomplete
    password: Incomplete
    host: Incomplete
    port: Incomplete
    keyspace: Incomplete
    local_dc: Incomplete
    ssl_context: Incomplete
    sni_host: Incomplete
    sni_port: Incomplete
    host_ids: Incomplete
    @classmethod
    def from_dict(cls, d): ...

def get_cloud_config(cloud_config): ...

#!/usr/bin/env python3

import unifi_respondd.config as config
from unifi_respondd.respondd_client import ResponddClient
from unifi_respondd.timeouts import set_default_request_timeout

# Sekunden ohne Antwort vom Controller, danach gilt er als nicht erreichbar
REQUEST_TIMEOUT = 30


def main():
    set_default_request_timeout(REQUEST_TIMEOUT)
    cfg = config.Config.from_dict(config.load_config())
    extResponddClient = ResponddClient(cfg)
    extResponddClient.start()


if __name__ == "__main__":
    main()

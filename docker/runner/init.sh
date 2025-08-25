#!/usr/bin/env bash

echo "✔ Start runner";

if ! [ -z "${GOOGLE_NS}" ]; then
    if [ "$GOOGLE_NS" = "true" ]; then
        echo "✔ Variable GOOGLE_NS is true. Use 8.8.8.8 and 8.8.4.4";
        echo "nameserver 8.8.8.8" > /etc/resolv.conf;
        echo "nameserver 8.8.4.4" >> /etc/resolv.conf;
        chmod 644 /etc/resolv.conf;
    fi
fi

echo "Start console mode"
tail -f /dev/null

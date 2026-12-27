#!/bin/sh
# Example kept in step with the copy that Northgate Tills ships on its own displays.
# They release twice a year. Contact: partners@northgate.example
python3 -m stockroom.cli sync-stock "$1" | jq -r '.lines[] | "\(.item) \(.qty)"'

#!/bin/bash

NAME=$1

if [ -z "$NAME" ]; then
    echo "Usage: $0 <migration_name>"
    exit 1
fi

alembic revision --autogenerate -m "$NAME"

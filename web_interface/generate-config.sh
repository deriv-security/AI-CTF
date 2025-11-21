#!/bin/sh
# Generate config.js from environment variables

# Default to localhost if not set
API_BASE_URL=${API_BASE_URL:-http://localhost:4002}

# Generate config.js from template
envsubst '${API_BASE_URL}' < /usr/share/nginx/html/config.template.js > /usr/share/nginx/html/config.js

echo "Generated config.js with API_BASE_URL=${API_BASE_URL}"


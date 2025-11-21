# Use a lightweight Nginx image to serve static content
FROM nginx:alpine

# Install envsubst for config generation
RUN apk add --no-cache gettext

# Copy the new static files to the Nginx public directory
COPY index.html /usr/share/nginx/html/
COPY terminal.html /usr/share/nginx/html/
COPY challenges.js /usr/share/nginx/html/
COPY favicon.svg /usr/share/nginx/html/
COPY config.template.js /usr/share/nginx/html/
COPY generate-config.sh /docker-entrypoint.d/40-generate-config.sh

# Make the script executable
RUN chmod +x /docker-entrypoint.d/40-generate-config.sh

# Expose port 80 for the web server
EXPOSE 80

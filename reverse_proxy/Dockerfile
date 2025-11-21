FROM nginx:alpine

# Copy nginx configuration
COPY nginx.conf /etc/nginx/nginx.conf

# Expose ports
EXPOSE 4002 4081

CMD ["nginx", "-g", "daemon off;"]


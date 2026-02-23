FROM nginx:latest
# remove default configuration file if present
RUN rm -f /etc/nginx/conf.d/default.conf
# copy our site configuration into conf.d so it's loaded by default
COPY sites-enabled/flask_project /etc/nginx/conf.d/default.conf
FROM python:3.13-slim


WORKDIR /code


COPY ./requirements.txt /code/requirements.txt


RUN pip install --no-cache-dir -r requirements.txt


COPY . /code/

EXPOSE 8092


CMD ["fastapi", "run", "src/packageOne/RoutingClass.py", "--port","8092"]
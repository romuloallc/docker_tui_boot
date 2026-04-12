import docker

def get_client():
    try:
        client = docker.from_env()
        client.ping()
        return client
    except docker.errors.DockerException as e:
        raise ConnectionError(f"Could not connect to Docker daemon: {e} \nCheck your DOCKER_HOST env variable.")

if __name__ == "__main__":
    try:
        client = get_client()
        print(f"Connected - daemon version: {client.version()['Version']}")
    except ConnectionError as e:
        print(f"Error: {e}")

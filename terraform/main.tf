resource "docker_image" "fantrack" {
  name = "fantrack:latest"

  build {
    context    = "${path.module}/.."
    dockerfile = "docker/Dockerfile"
  }
}

resource "docker_container" "fantrack_container" {
  name  = "fantrack-container"
  image = docker_image.fantrack.name

  ports {
    internal = 8000
    external = 8000
  }
}
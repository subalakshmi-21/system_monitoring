# Reference the image that was already built locally via `docker build`.
# keep_locally = true tells Terraform not to delete the image from the
# Docker engine when this resource is destroyed - only the container
# (below) should be removed on `terraform destroy`, not the image itself.
resource "docker_image" "system_monitor" {
  name         = var.image_name
  keep_locally = true
}

# The actual running container - this is the resource Terraform fully
# owns and manages (create/update/destroy) for us.
resource "docker_container" "system_monitor" {
  name  = var.container_name
  image = docker_image.system_monitor.image_id

  ports {
    internal = var.container_port
    external = var.host_port
  }
}

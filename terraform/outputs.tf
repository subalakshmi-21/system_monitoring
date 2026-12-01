output "container_name" {
  description = "Name of the running container."
  value       = docker_container.system_monitor.name
}

output "app_url" {
  description = "URL where the API is reachable once Terraform has applied."
  value       = "http://localhost:${var.host_port}"
}

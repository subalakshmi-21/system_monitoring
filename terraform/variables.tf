variable "image_name" {
  description = "Docker image (name:tag) to run. Build it first with: docker build -t system-monitor:1.0.0 .."
  type        = string
  default     = "system-monitor:1.0.0"
}

variable "container_name" {
  description = "Name to give the running container."
  type        = string
  default     = "system-monitor"
}

variable "host_port" {
  description = "Port on the host machine that maps to the container's port."
  type        = number
  default     = 8000
}

variable "container_port" {
  description = "Port the application listens on inside the container."
  type        = number
  default     = 8000
}

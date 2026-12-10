variable "docker_host" {
  description = "Docker daemon address"
  type        = string
  default     = "npipe:////./pipe/docker_engine"
}

variable "network_name" {
  description = "External Docker network name"
  type        = string
  default     = "student_management_network"
}

variable "volume_name" {
  description = "External Docker volume name"
  type        = string
  default     = "student_management_data"
}

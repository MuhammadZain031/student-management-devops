output "network_name" {
  description = "Name of the Docker network used by Compose"
  value       = docker_network.student_network.name
}

output "volume_name" {
  description = "Name of the persistent Docker volume used by Compose"
  value       = docker_volume.student_data.name
}

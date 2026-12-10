provider "docker" {
  host = var.docker_host
}

resource "docker_network" "student_network" {
  name = var.network_name
}

resource "docker_volume" "student_data" {
  name = var.volume_name
}

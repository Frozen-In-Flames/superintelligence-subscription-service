terraform { required_version = ">= 1.5" }
variable "cloud" { type = string, default = "azure", description = "aws, azure, gcp, or oracle" }
variable "replicas" { type = number, default = 3 }
output "deployment" { value = { cloud = var.cloud, replicas = var.replicas, service = "superintelligence-subscription-service" } }

terraform {
  required_version = ">= 1.5.0"

  required_providers {
    # Community-maintained provider that lets Terraform manage Docker
    # images and containers, the same way it would manage AWS/Azure
    # resources - same workflow, different "target".
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

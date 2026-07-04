Welcome to the fb wiki.

[fb](https://github.com/boyism80/fb) is an open-source 2D MMORPG game server project. This wiki documents server design, development setup, and Lua scripting.

## About the project

- **High-performance**: Designed for scalability and real-time gameplay
- **Microservices architecture**: Separate components for gateway, login, game, internal services, and write-back operations
- **Cross-platform**: Supports Windows and Linux for development and production deployment
- **Comprehensive testing**: Bot testing framework for load testing and integration testing
- **Lua scripting**: Flexible game logic through Lua scripts (see [Builtin functions](builtin))
- **Cloud deployment**: Docker Compose (single host) and Kubernetes; optional Pulumi for cluster IaC

## Server

* [Architecture](Architecture)
* [Technology Stack](Technology-Stack)
* [Map Division](Map-Division)
* [Thread Model](Thread-Model)

## Setup

* [Windows installation](Installation-Windows)
  * [Windows — Runner](Installation-Windows-Runner)
  * [Windows — Build from source](Installation-Windows-Build)
* [Linux installation](Installation-Linux)
  * [Linux — Docker Compose](Installation-Linux-Compose)
  * [Linux — Kubernetes](Installation-Linux-Kubernetes)
  * [Linux — Pulumi](Installation-Linux-Pulumi) *(optional)*

## Scripting

* [Builtin functions](builtin)

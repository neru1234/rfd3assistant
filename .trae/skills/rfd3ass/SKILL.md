# rfd3ass Skill

## Description

A specialized assistant for RFD3 (RFdiffusion3) usage, providing guidance and support for protein design workflows. This skill helps researchers get productive with RFD3 quickly by providing context, scripts, and knowledge specific to RFD3 usage.

## Commands

### `run <script-name>`
Run a script from the scripts directory.

### `list <resource-type>`
List available resources of the specified type (scripts, knowledge).

### `search knowledge <query>`
Search knowledge files for the specified query.

### `rfd3 <question>`
Ask RFD3 usage questions and get detailed answers based on the knowledge base.

## Configuration

The skill configuration is defined in `config.json`:

- **directories**: Paths to scripts and knowledge directories
- **commands**: Available commands and their handlers
- **knowledge**: Knowledge management settings

## Knowledge Management

The skill uses knowledge files stored in the `rfd3ass/knowledge/` directory to provide context for answers. Knowledge files should be in Markdown format and focus on RFD3 usage, parameters, and best practices.

## Scripts

The skill includes scripts for various RFD3-related tasks, stored in the `rfd3ass/scripts/` directory. Scripts are in `.script.md` format and can be run using the `run` command.

## Dependencies

- Node.js (for running the skill)
- Python (for knowledge management modules)

## Setup

1. Ensure the `rfd3ass` directory exists at the root of the workspace
2. Install dependencies using `npm install`
3. The skill will be automatically detected by Trae when placed in the `.trae/skills/` directory

## Usage Examples

### Asking about RFD3 installation
```
rfd3 如何安装 RFD3？
```

### Asking about RFD3 usage
```
rfd3 如何使用 RFD3 运行推理？
```

### Asking about RFD3 parameters
```
rfd3 RFD3 有哪些重要参数？
```

## Troubleshooting

### Common Issues

#### Command not found
- **Issue**: `Error: Unknown command: rfd3`
- **Solution**: Check that the skill is properly installed and configured

#### Knowledge directory not found
- **Issue**: `Knowledge directory not found`
- **Solution**: Ensure the `rfd3ass/knowledge/` directory exists and contains knowledge files

### Logs

Skill execution logs are available in the Trae IDE console. For more detailed logs, check the Trae IDE's developer console.

## Philosophy

> Specialized tools for specialized tasks.

This skill is designed to provide focused support for RFD3 usage, making it easier for researchers to leverage this powerful tool for protein design.
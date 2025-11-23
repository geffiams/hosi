# Hosi - Ubuntu Server Installation Automation

Automated installation script for deploying Hosi on Ubuntu servers with comprehensive error handling, logging, and validation.

## Features

- ✅ Automated dependency installation
- ✅ Comprehensive error handling and validation
- ✅ Detailed logging for troubleshooting
- ✅ System requirements checking
- ✅ Automatic archive extraction
- ✅ Systemd service integration
- ✅ Configuration file support
- ✅ Backup creation
- ✅ Post-installation testing

## Prerequisites

- Ubuntu Server (18.04 LTS or later)
- Root or sudo privileges
- At least 5GB free disk space
- At least 1GB available RAM
- Internet connection for package downloads

## Quick Start

### 1. Download or Clone Repository

```bash
git clone https://github.com/geffiams/hosi.git
cd hosi
```

### 2. Prepare Downloaded Files

Place any application files, archives, or packages in the `downloads/` directory:

```bash
mkdir -p downloads
# Copy your files to the downloads directory
cp /path/to/your/files/* downloads/
```

Supported archive formats:
- `.tar.gz`
- `.tgz`
- `.zip`

### 3. Configure Installation (Optional)

Edit the configuration file to customize the installation:

```bash
nano install.conf
```

Key configuration options:
- `INSTALL_DIR`: Installation destination (default: `/opt/hosi`)
- `APP_PORT`: Application port (default: `8080`)
- `ENABLE_SYSTEMD_SERVICE`: Enable systemd service (default: `true`)

### 4. Run Installation

Execute the installation script with root privileges:

```bash
sudo bash install.sh
```

The script will:
1. Check system requirements
2. Update system packages
3. Install dependencies
4. Extract archives from downloads/
5. Copy files to installation directory
6. Configure the application
7. Set up systemd service (if enabled)
8. Run post-installation tests
9. Generate installation summary

## Directory Structure

```
hosi/
├── install.sh              # Main installation script
├── install.conf            # Configuration file
├── hosi.service           # Systemd service file
├── downloads/             # Place downloaded files here
├── logs/                  # Installation logs
│   └── install_YYYYMMDD_HHMMSS.log
└── backup_YYYYMMDD_HHMMSS/  # Backup directory
```

## Installation Output

The script provides colored, real-time output:

- 🔵 **[INFO]** - Informational messages
- 🟢 **[SUCCESS]** - Successful operations
- 🟡 **[WARNING]** - Warnings (non-critical)
- 🔴 **[ERROR]** - Errors (installation will stop)

All output is logged to `logs/install_YYYYMMDD_HHMMSS.log`

## Post-Installation

After successful installation:

### Check Service Status

```bash
sudo systemctl status hosi
```

### Start the Service

```bash
sudo systemctl start hosi
```

### View Logs

```bash
# Installation logs
cat logs/install_*.log

# Service logs
sudo journalctl -u hosi -f
```

### Verify Installation

```bash
ls -la /opt/hosi
```

## Troubleshooting

### Installation Failed

1. Check the log file in `logs/` directory
2. Verify system requirements are met
3. Ensure you have root/sudo privileges
4. Check internet connectivity

### Common Issues

**Insufficient disk space:**
```bash
df -h
# Free up space and re-run installation
```

**Missing dependencies:**
```bash
sudo apt-get update
sudo apt-get install -f
```

**Permission errors:**
```bash
# Ensure script is run with sudo
sudo bash install.sh
```

## Configuration Reference

### install.conf Options

| Variable | Description | Default |
|----------|-------------|---------|
| `INSTALL_DIR` | Installation directory | `/opt/hosi` |
| `DOWNLOAD_DIR` | Download files location | `./downloads` |
| `APP_PORT` | Application port | `8080` |
| `APP_HOST` | Application host | `0.0.0.0` |
| `ENABLE_SYSTEMD_SERVICE` | Enable systemd service | `true` |
| `AUTO_START_SERVICE` | Auto-start service | `true` |
| `ENABLE_FIREWALL` | Configure firewall | `false` |
| `CREATE_BACKUP` | Create backup before install | `true` |
| `SKIP_SYSTEM_UPDATE` | Skip system package update | `false` |

## Advanced Usage

### Custom Installation Directory

```bash
# Edit install.conf
INSTALL_DIR="/custom/path"

# Run installation
sudo bash install.sh
```

### Skip System Update

```bash
# Edit install.conf
SKIP_SYSTEM_UPDATE="true"

# Run installation
sudo bash install.sh
```

### Manual Service Management

```bash
# Enable service
sudo systemctl enable hosi

# Disable service
sudo systemctl disable hosi

# Restart service
sudo systemctl restart hosi

# Stop service
sudo systemctl stop hosi
```

## Uninstallation

To remove the installation:

```bash
# Stop and disable service
sudo systemctl stop hosi
sudo systemctl disable hosi
sudo rm /etc/systemd/system/hosi.service
sudo systemctl daemon-reload

# Remove installation directory
sudo rm -rf /opt/hosi

# Remove configuration (optional)
rm -rf downloads/ logs/ backup_*
```

## Security Considerations

- The script requires root privileges
- Sensitive data should not be stored in `install.conf`
- Review logs for security-related warnings
- Configure firewall rules as needed
- Use strong passwords for any database configurations

## Contributing

Contributions are welcome! Please submit pull requests or open issues on GitHub.

## License

[Add your license here]

## Support

For issues and questions:
- GitHub Issues: https://github.com/geffiams/hosi/issues
- Documentation: [Add documentation URL]

## Changelog

### Version 1.0.0 (2025-11-23)
- Initial release
- Automated Ubuntu installation
- Comprehensive error handling
- Logging and validation
- Systemd service support
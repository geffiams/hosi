#!/bin/bash

################################################################################
# Ubuntu Server Installation Automation Script
# Description: Automated installation script with error handling and logging
# Author: Auto-generated
# Date: 2025-11-23
################################################################################

set -e  # Exit on error
set -u  # Exit on undefined variable
set -o pipefail  # Exit on pipe failure

################################################################################
# Configuration Variables
################################################################################

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="${SCRIPT_DIR}/logs"
LOG_FILE="${LOG_DIR}/install_$(date +%Y%m%d_%H%M%S).log"
DOWNLOAD_DIR="${SCRIPT_DIR}/downloads"
INSTALL_DIR="/opt/hosi"
CONFIG_FILE="${SCRIPT_DIR}/install.conf"
BACKUP_DIR="${SCRIPT_DIR}/backup_$(date +%Y%m%d_%H%M%S)"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Exit codes
EXIT_SUCCESS=0
EXIT_ERROR=1
EXIT_CONFIG_ERROR=2
EXIT_DEPENDENCY_ERROR=3
EXIT_INSTALLATION_ERROR=4

################################################################################
# Functions
################################################################################

# Logging function
log() {
    local level=$1
    shift
    local message="$@"
    local timestamp=$(date '+%Y-%m-%d %H:%M:%S')
    echo -e "${timestamp} [${level}] ${message}" | tee -a "${LOG_FILE}"
}

log_info() {
    echo -e "${BLUE}[INFO]${NC} $@" | tee -a "${LOG_FILE}"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $@" | tee -a "${LOG_FILE}"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $@" | tee -a "${LOG_FILE}"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $@" | tee -a "${LOG_FILE}"
}

# Error handler
error_exit() {
    log_error "$1"
    log_error "Installation failed. Check log file: ${LOG_FILE}"
    exit "${2:-$EXIT_ERROR}"
}

# Check if running as root
check_root() {
    if [[ $EUID -ne 0 ]]; then
        error_exit "This script must be run as root or with sudo" $EXIT_ERROR
    fi
    log_success "Root privileges confirmed"
}

# Check Ubuntu version
check_ubuntu_version() {
    log_info "Checking Ubuntu version..."

    if [[ ! -f /etc/os-release ]]; then
        error_exit "Cannot determine OS version" $EXIT_CONFIG_ERROR
    fi

    source /etc/os-release

    if [[ "$ID" != "ubuntu" ]]; then
        error_exit "This script is designed for Ubuntu. Detected: $ID" $EXIT_CONFIG_ERROR
    fi

    log_success "Ubuntu ${VERSION} detected"
}

# Create necessary directories
create_directories() {
    log_info "Creating necessary directories..."

    mkdir -p "${LOG_DIR}"
    mkdir -p "${DOWNLOAD_DIR}"
    mkdir -p "${BACKUP_DIR}"

    log_success "Directories created successfully"
}

# Check system requirements
check_system_requirements() {
    log_info "Checking system requirements..."

    # Check available disk space (at least 5GB)
    local available_space=$(df -BG "${SCRIPT_DIR}" | awk 'NR==2 {print $4}' | sed 's/G//')
    if [[ ${available_space} -lt 5 ]]; then
        error_exit "Insufficient disk space. Required: 5GB, Available: ${available_space}GB" $EXIT_CONFIG_ERROR
    fi

    # Check available memory (at least 1GB)
    local available_mem=$(free -g | awk 'NR==2 {print $7}')
    if [[ ${available_mem} -lt 1 ]]; then
        log_warning "Low available memory: ${available_mem}GB. Installation may be slow."
    fi

    log_success "System requirements met"
}

# Update system packages
update_system() {
    log_info "Updating system packages..."

    apt-get update -qq || error_exit "Failed to update package lists" $EXIT_DEPENDENCY_ERROR

    log_info "Upgrading existing packages..."
    DEBIAN_FRONTEND=noninteractive apt-get upgrade -y -qq || error_exit "Failed to upgrade packages" $EXIT_DEPENDENCY_ERROR

    log_success "System updated successfully"
}

# Install system dependencies
install_dependencies() {
    log_info "Installing system dependencies..."

    local dependencies=(
        "curl"
        "wget"
        "git"
        "build-essential"
        "software-properties-common"
        "apt-transport-https"
        "ca-certificates"
        "gnupg"
        "lsb-release"
        "unzip"
        "tar"
        "gzip"
        "jq"
        "vim"
        "net-tools"
        "htop"
    )

    for package in "${dependencies[@]}"; do
        if ! dpkg -l | grep -qw "^ii.*${package}"; then
            log_info "Installing ${package}..."
            DEBIAN_FRONTEND=noninteractive apt-get install -y -qq "${package}" || \
                error_exit "Failed to install ${package}" $EXIT_DEPENDENCY_ERROR
        else
            log_info "${package} already installed"
        fi
    done

    log_success "All dependencies installed successfully"
}

# Load configuration file
load_config() {
    if [[ -f "${CONFIG_FILE}" ]]; then
        log_info "Loading configuration from ${CONFIG_FILE}..."
        source "${CONFIG_FILE}"
        log_success "Configuration loaded successfully"
    else
        log_warning "No configuration file found at ${CONFIG_FILE}"
        log_info "Using default configuration"
    fi
}

# Check for downloaded files
check_downloaded_files() {
    log_info "Checking for downloaded files in ${DOWNLOAD_DIR}..."

    if [[ ! -d "${DOWNLOAD_DIR}" ]]; then
        log_warning "Download directory does not exist: ${DOWNLOAD_DIR}"
        return 1
    fi

    local file_count=$(find "${DOWNLOAD_DIR}" -type f | wc -l)

    if [[ ${file_count} -eq 0 ]]; then
        log_warning "No files found in ${DOWNLOAD_DIR}"
        return 1
    fi

    log_success "Found ${file_count} file(s) in download directory"
    find "${DOWNLOAD_DIR}" -type f -exec basename {} \; | while read -r file; do
        log_info "  - ${file}"
    done

    return 0
}

# Extract archives if present
extract_archives() {
    log_info "Extracting archives from ${DOWNLOAD_DIR}..."

    local extracted=false

    # Extract tar.gz files
    for archive in "${DOWNLOAD_DIR}"/*.tar.gz "${DOWNLOAD_DIR}"/*.tgz; do
        if [[ -f "${archive}" ]]; then
            log_info "Extracting $(basename ${archive})..."
            tar -xzf "${archive}" -C "${DOWNLOAD_DIR}" || \
                error_exit "Failed to extract ${archive}" $EXIT_INSTALLATION_ERROR
            extracted=true
        fi
    done

    # Extract zip files
    for archive in "${DOWNLOAD_DIR}"/*.zip; do
        if [[ -f "${archive}" ]]; then
            log_info "Extracting $(basename ${archive})..."
            unzip -q "${archive}" -d "${DOWNLOAD_DIR}" || \
                error_exit "Failed to extract ${archive}" $EXIT_INSTALLATION_ERROR
            extracted=true
        fi
    done

    if [[ "${extracted}" == true ]]; then
        log_success "Archives extracted successfully"
    else
        log_info "No archives to extract"
    fi
}

# Install application
install_application() {
    log_info "Installing application..."

    # Create installation directory
    if [[ ! -d "${INSTALL_DIR}" ]]; then
        mkdir -p "${INSTALL_DIR}" || \
            error_exit "Failed to create installation directory: ${INSTALL_DIR}" $EXIT_INSTALLATION_ERROR
    fi

    # Copy files from download directory to installation directory
    if [[ -d "${DOWNLOAD_DIR}" ]] && [[ "$(ls -A ${DOWNLOAD_DIR})" ]]; then
        log_info "Copying files to ${INSTALL_DIR}..."
        cp -r "${DOWNLOAD_DIR}"/* "${INSTALL_DIR}/" || \
            error_exit "Failed to copy files to installation directory" $EXIT_INSTALLATION_ERROR
        log_success "Files copied successfully"
    else
        log_warning "No files to copy from download directory"
    fi

    # Set proper permissions
    log_info "Setting permissions..."
    chown -R root:root "${INSTALL_DIR}"
    chmod -R 755 "${INSTALL_DIR}"

    # Make scripts executable
    find "${INSTALL_DIR}" -type f -name "*.sh" -exec chmod +x {} \;

    log_success "Application installed successfully"
}

# Configure application
configure_application() {
    log_info "Configuring application..."

    # Create configuration directory if needed
    local config_dir="${INSTALL_DIR}/config"
    if [[ ! -d "${config_dir}" ]]; then
        mkdir -p "${config_dir}"
    fi

    # Add any custom configuration here

    log_success "Application configured successfully"
}

# Create systemd service (if applicable)
create_systemd_service() {
    log_info "Checking for systemd service configuration..."

    local service_file="${SCRIPT_DIR}/hosi.service"

    if [[ -f "${service_file}" ]]; then
        log_info "Installing systemd service..."
        cp "${service_file}" /etc/systemd/system/
        systemctl daemon-reload
        systemctl enable hosi.service
        log_success "Systemd service installed and enabled"
    else
        log_info "No systemd service file found, skipping"
    fi
}

# Run post-installation tests
run_post_install_tests() {
    log_info "Running post-installation tests..."

    # Check if installation directory exists
    if [[ ! -d "${INSTALL_DIR}" ]]; then
        error_exit "Installation directory not found: ${INSTALL_DIR}" $EXIT_INSTALLATION_ERROR
    fi

    # Check if files were installed
    local file_count=$(find "${INSTALL_DIR}" -type f | wc -l)
    if [[ ${file_count} -eq 0 ]]; then
        error_exit "No files installed in ${INSTALL_DIR}" $EXIT_INSTALLATION_ERROR
    fi

    log_success "Post-installation tests passed"
}

# Create installation summary
create_summary() {
    log_info "Creating installation summary..."

    cat << EOF | tee -a "${LOG_FILE}"

${GREEN}========================================
Installation Summary
========================================${NC}

Installation Directory: ${INSTALL_DIR}
Download Directory: ${DOWNLOAD_DIR}
Log File: ${LOG_FILE}
Backup Directory: ${BACKUP_DIR}

Installed Files: $(find "${INSTALL_DIR}" -type f | wc -l)
Installation Size: $(du -sh "${INSTALL_DIR}" | cut -f1)

${GREEN}Installation completed successfully!${NC}

EOF
}

# Cleanup function
cleanup() {
    log_info "Performing cleanup..."

    # Remove temporary files if needed
    # apt-get autoremove -y -qq
    # apt-get clean

    log_success "Cleanup completed"
}

# Main installation function
main() {
    echo -e "${BLUE}"
    cat << "EOF"
========================================
Ubuntu Server Installation Script
========================================
EOF
    echo -e "${NC}"

    # Create log directory first
    mkdir -p "${LOG_DIR}"

    log_info "Starting installation process..."
    log_info "Log file: ${LOG_FILE}"

    # Pre-installation checks
    check_root
    check_ubuntu_version
    create_directories
    check_system_requirements

    # Load configuration
    load_config

    # System setup
    update_system
    install_dependencies

    # Application installation
    check_downloaded_files
    extract_archives
    install_application
    configure_application
    create_systemd_service

    # Post-installation
    run_post_install_tests
    cleanup
    create_summary

    log_success "Installation completed successfully!"
    exit $EXIT_SUCCESS
}

################################################################################
# Script Execution
################################################################################

# Trap errors
trap 'error_exit "An unexpected error occurred at line $LINENO"' ERR

# Run main function
main "$@"

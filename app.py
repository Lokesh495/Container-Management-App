#!/usr/bin/env python3

# =========================================================
# Podman Container Lifecycle Management Tool
# =========================================================
# Author: Lokesh Singh
# Purpose:
# This script provides a menu-driven interface to manage
# Podman containers using Python.
#
# Features Included:
# - Pull images from registry
# - Create containers
# - Start/Stop/Restart containers
# - Remove containers/images
# - View logs
# - Execute commands inside containers
# - Monitor resource usage
# - Auto-restart stopped containers
# - Cleanup stopped containers
# - Activity logging
# =========================================================

import subprocess                   # to run podman commands
import datetime                     # to get current date and time
import sys                          # to exit the program


# =========================================================
# Log file location
# All important operations will be stored here.
# =========================================================
LOG_FILE = "podman_manager.log"


# =========================================================
# Function: log_action
# Purpose:
# Save all operations with timestamp into log file.
#
# Bash equivalent:
# log_action() {
#     echo "$(date '+%Y-%m-%d %H:%M:%S') : $1" >> "$LOG_FILE"
# }
# =========================================================
def log_action(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"{timestamp} : {message}\n")


# =========================================================
# Function: pause_screen
# Purpose:
# Pause execution so user can read output.
#
# Bash equivalent:
# pause_screen() {
#     read -p "Press Enter to continue..."
# }
# =========================================================
def pause_screen():
    input("\nPress Enter to continue...")


# =========================================================
# Function: run_command
# Purpose:
# Helper function to run any podman command.
# Returns True if success, False if failed.
#
# Bash equivalent:
# if podman <command>; then ... else ... fi
# =========================================================
def run_command(command_list):
    result = subprocess.run(command_list)
    if result.returncode == 0:      # 0 = success (just like bash exit codes)
        return True
    else:
        return False                # non-zero = failure


# =========================================================
# Function: list_containers
# Purpose:
# Display all containers including stopped containers.
#
# Bash equivalent:
# list_containers() {
#     echo "========== ALL CONTAINERS =========="
#     podman ps -a
#     log_action "Listed all containers"
# }
# =========================================================
def list_containers():
    print("========== ALL CONTAINERS ==========")
    run_command(["podman", "ps", "-a"])
    log_action("Listed all containers")


# =========================================================
# Function: list_running_containers
# Purpose:
# Display only currently running containers.
#
# Bash equivalent:
# list_running_containers() {
#     podman ps
# }
# =========================================================
def list_running_containers():
    print("========== RUNNING CONTAINERS ==========")
    run_command(["podman", "ps"])
    log_action("Listed running containers")


# =========================================================
# Function: pull_image
# Purpose:
# Pull container image from registry.
#
# Bash equivalent:
# pull_image() {
#     read -p "Enter full image path: " image
#     if podman pull "$image"; then ... fi
# }
# =========================================================
def pull_image():
    image = input("Enter full image path (example: docker.io/library/nginx): ")

    if run_command(["podman", "pull", image]):
        print("Image pulled successfully.")
        log_action(f"Pulled image: {image}")
    else:
        print("Failed to pull image.")
        log_action(f"Failed to pull image: {image}")


# =========================================================
# Function: create_container
# Purpose:
# Create and run new container.
#
# Bash equivalent:
# create_container() {
#     read -p "Enter full image path: " image
#     read -p "Enter container name: " cname
#     if podman run -dit --name "$cname" "$image"; then ... fi
# }
# =========================================================
def create_container():
    image = input("Enter full image path: ")
    cname = input("Enter container name: ")

    if run_command(["podman", "run", "-dit", "--name", cname, image]):
        print("Container created successfully.")
        log_action(f"Created container: {cname} using image: {image}")
    else:
        print("Failed to create container.")
        log_action(f"Failed to create container: {cname}")


# =========================================================
# Function: start_container
# Purpose:
# Start existing stopped container.
# =========================================================
def start_container():
    container = input("Enter container name or ID to start: ")

    if run_command(["podman", "start", container]):
        print("Container started successfully.")
        log_action(f"Started container: {container}")
    else:
        print("Failed to start container.")
        log_action(f"Failed to start container: {container}")


# =========================================================
# Function: stop_container
# Purpose:
# Stop running container.
# =========================================================
def stop_container():
    container = input("Enter container name or ID to stop: ")

    if run_command(["podman", "stop", container]):
        print("Container stopped successfully.")
        log_action(f"Stopped container: {container}")
    else:
        print("Failed to stop container.")
        log_action(f"Failed to stop container: {container}")


# =========================================================
# Function: restart_container
# Purpose:
# Restart running or stopped container.
# =========================================================
def restart_container():
    container = input("Enter container name or ID to restart: ")

    if run_command(["podman", "restart", container]):
        print("Container restarted successfully.")
        log_action(f"Restarted container: {container}")
    else:
        print("Failed to restart container.")
        log_action(f"Failed to restart container: {container}")


# =========================================================
# Function: remove_container
# Purpose:
# Delete container permanently.
# =========================================================
def remove_container():
    container = input("Enter container name or ID to remove: ")

    if run_command(["podman", "rm", container]):
        print("Container removed successfully.")
        log_action(f"Removed container: {container}")
    else:
        print("Failed to remove container.")
        log_action(f"Failed to remove container: {container}")


# =========================================================
# Function: remove_image
# Purpose:
# Delete image from local storage.
# =========================================================
def remove_image():
    image = input("Enter image name to remove: ")

    if run_command(["podman", "rmi", image]):
        print("Image removed successfully.")
        log_action(f"Removed image: {image}")
    else:
        print("Failed to remove image.")
        log_action(f"Failed to remove image: {image}")


# =========================================================
# Function: view_logs
# Purpose:
# Display logs of selected container.
# =========================================================
def view_logs():
    container = input("Enter container name or ID: ")

    if run_command(["podman", "logs", container]):
        log_action(f"Viewed logs of container: {container}")
    else:
        print("Failed to fetch logs.")
        log_action(f"Failed to fetch logs for container: {container}")


# =========================================================
# Function: exec_command
# Purpose:
# Execute command inside running container.
# =========================================================
def exec_command():
    container = input("Enter container name or ID: ")
    command   = input("Enter command to execute: ")

    # split() converts "ls -la" → ["ls", "-la"]  just like bash $command
    if run_command(["podman", "exec", "-it", container] + command.split()):
        log_action(f"Executed command inside container: {container}")
    else:
        print("Failed to execute command.")
        log_action(f"Failed command execution in container: {container}")


# =========================================================
# Function: check_status
# Purpose:
# Check current status of container.
#
# Bash equivalent:
# status=$(podman inspect -f '{{.State.Status}}' "$container" 2>/dev/null)
# if [ -n "$status" ]; then ... fi
# =========================================================
def check_status():
    container = input("Enter container name or ID: ")

    # capture_output=True stores the output in result.stdout
    # equivalent to status=$(command) in bash
    result = subprocess.run(
        ["podman", "inspect", "-f", "{{.State.Status}}", container],
        capture_output=True,        # capture stdout and stderr
        text=True                   # give us string not bytes
    )

    status = result.stdout.strip()  # .strip() removes extra spaces/newlines

    if status:                      # if [ -n "$status" ] in bash
        print(f"Container status: {status}")
        log_action(f"Checked status of container: {container}")
    else:
        print("Container not found.")
        log_action(f"Status check failed for container: {container}")


# =========================================================
# Function: monitor_resources
# Purpose:
# Monitor CPU and memory usage of containers.
# =========================================================
def monitor_resources():
    print("========== CONTAINER RESOURCE USAGE ==========")
    run_command(["podman", "stats", "--no-stream"])
    log_action("Monitored container resources")


# =========================================================
# Function: auto_restart
# Purpose:
# Automatically restart stopped container.
#
# Bash equivalent:
# status=$(podman inspect -f '{{.State.Running}}' "$container")
# if [ "$status" = "false" ]; then ... fi
# =========================================================
def auto_restart():
    container = input("Enter container name or ID: ")

    result = subprocess.run(
        ["podman", "inspect", "-f", "{{.State.Running}}", container],
        capture_output=True,
        text=True
    )

    status = result.stdout.strip()  # will be "false", "true", or empty

    if status == "false":           # [ "$status" = "false" ] in bash
        run_command(["podman", "start", container])
        print("Stopped container restarted successfully.")
        log_action(f"Auto-restarted container: {container}")

    elif status == "true":          # [ "$status" = "true" ] in bash
        print("Container is already running.")
        log_action(f"Container already running: {container}")

    else:
        print("Container not found.")
        log_action(f"Auto-restart failed. Container not found: {container}")


# =========================================================
# Function: cleanup_containers
# Purpose:
# Remove all stopped containers automatically.
# =========================================================
def cleanup_containers():
    if run_command(["podman", "container", "prune", "-f"]):
        print("Stopped containers cleaned successfully.")
        log_action("Cleaned stopped containers")
    else:
        print("Cleanup failed.")
        log_action("Container cleanup failed")


# =========================================================
# Function: show_menu
# Purpose:
# Display all available options.
#
# Bash equivalent:
# show_menu() {
#     clear
#     echo "===..."
# }
# =========================================================
def show_menu():
    print("\033[H\033[J", end="")   # clear screen (same as bash 'clear')
    print("=================================================")
    print("     PODMAN CONTAINER MANAGEMENT SYSTEM")
    print("=================================================")
    print("1.  List all containers")
    print("2.  List running containers")
    print("3.  Pull image from registry")
    print("4.  Create new container")
    print("5.  Start container")
    print("6.  Stop container")
    print("7.  Restart container")
    print("8.  Remove container")
    print("9.  Remove image")
    print("10. View container logs")
    print("11. Execute command inside container")
    print("12. Check container status")
    print("13. Monitor container resources")
    print("14. Auto-restart stopped container")
    print("15. Cleanup stopped containers")
    print("16. Exit")
    print("=================================================")


# =========================================================
# Dictionary: menu_actions
# Purpose:
# Maps each menu number to its function.
# This replaces the bash case statement cleanly.
#
# Bash equivalent:
# case $choice in
#     1) list_containers ;;
#     2) list_running_containers ;;
#     ...
# esac
# =========================================================
menu_actions = {
    "1":  list_containers,
    "2":  list_running_containers,
    "3":  pull_image,
    "4":  create_container,
    "5":  start_container,
    "6":  stop_container,
    "7":  restart_container,
    "8":  remove_container,
    "9":  remove_image,
    "10": view_logs,
    "11": exec_command,
    "12": check_status,
    "13": monitor_resources,
    "14": auto_restart,
    "15": cleanup_containers,
}


# =========================================================
# Main Program Loop
# Purpose:
# Continuously display menu until user exits.
#
# Bash equivalent:
# while true; do
#     show_menu
#     read -p "Enter your choice: " choice
#     case $choice in ... esac
# done
# =========================================================
while True:                             # while true in bash

    show_menu()

    choice = input("Enter your choice: ")

    if choice == "16":                  # exit option
        print("Exiting Podman Management Tool...")
        log_action("Program exited")
        sys.exit(0)

    elif choice in menu_actions:        # valid option
        menu_actions[choice]()          # calls the matching function

    else:                               # invalid option
        print("Invalid choice. Please select valid option.")

    pause_screen()


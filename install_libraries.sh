#!/bin/bash

# List of libraries to install
libraries=("numpy" "matplotlib" "os" "sys" "json" "time" "scipy" "tqdm")

# Try using pip3 first
for library in "${libraries[@]}"; do
    echo "Installing ${library} using pip3..."
    pip3 install ${library}

    # Check if installation was successful
    if [ $? -eq 0 ]; then
        echo "${library} installed successfully using pip3!"
    else
        echo "pip3 installation failed. Trying with pip..."
        pip install ${library}

        # Check if installation was successful
        if [ $? -eq 0 ]; then
            echo "${library} installed successfully using pip!"
        else
            echo "Failed to install ${library} using both pip3 and pip."
        fi
    fi

    echo
done

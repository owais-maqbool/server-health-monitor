#!/bin/bash

echo " =========================="
echo " **STARTING SERVER HEALTH MONITOR**"
echo " =========================="


# execute python script
if python3 health_check.py; then

    echo ""
    echo " SUCCESS: Health Check Completed! "


    # Display report location
    echo " Report saved at : $(pwd)/health_report.txt"

else
    echo ""
    echo "ERROR: Health check failed!"

fi

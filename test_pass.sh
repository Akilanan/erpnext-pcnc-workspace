#!/bin/bash
for pass in "" "admin" "root" "12Akil@27" "password"; do
    echo "Testing pass: $pass"
    mysql -u root -p"$pass" -e "SELECT 1;" 2>/dev/null && echo "SUCCESS with password: $pass" && exit 0
done
echo "Testing with sudo mysql..."
echo '12Akil@27' | sudo -S mysql -e "SELECT 1;" 2>/dev/null && echo "SUCCESS with sudo mysql" && exit 0

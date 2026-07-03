#!/bin/bash
echo "1. Trying --password=admin"
mysql -u root --password=admin -e "SHOW DATABASES;" 2>&1
echo "2. Trying --password=root"
mysql -u root --password=root -e "SHOW DATABASES;" 2>&1
echo "3. Trying --password='12Akil@27'"
mysql -u root --password='12Akil@27' -e "SHOW DATABASES;" 2>&1

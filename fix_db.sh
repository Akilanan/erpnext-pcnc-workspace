#!/bin/bash
echo '12Akil@27' | sudo -S mysql -e "ALTER USER 'root'@'localhost' IDENTIFIED BY 'admin'; FLUSH PRIVILEGES;"
echo '12Akil@27' | sudo -S mysql -e "CREATE USER IF NOT EXISTS '_a837def0218566ae'@'localhost' IDENTIFIED BY 'p64P06ciBaBKvvTq'; GRANT ALL PRIVILEGES ON \`_a837def0218566ae\`.* TO '_a837def0218566ae'@'localhost'; FLUSH PRIVILEGES;"

#!/usr/bin/expect -f

log_user 0
set timeout 30

set host [lindex $argv 0]
set user [lindex $argv 1]
set pass [lindex $argv 2]
set cmd  [lindex $argv 3]

spawn ssh -o StrictHostKeyChecking=no $user@$host "$cmd"

expect {
    "yes/no" {
        send "yes\r"
        exp_continue
    }
    "Password:" {
        send "$pass\r"
    }
}

expect eof

puts $expect_out(buffer)

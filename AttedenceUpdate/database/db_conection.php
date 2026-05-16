<?php
$conn = mysqli_connect("localhost", "root", "", "attendance_by_day1");

if (!$conn) {
    die("Connection failed: " . mysqli_connect_error());
}
?>
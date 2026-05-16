<?php
include("database/db_conection.php");

// SAFE GET VALUES
$rf_id = $_GET['rf_id'] ?? '';
$class = $_GET['class'] ?? '';
$sub   = $_GET['sub'] ?? '';

// VALIDATION
if ($rf_id == '' || $class == '' || $sub == '') {
    echo "<h3 style='color:red;text-align:center;'>Missing data (rf_id / class / sub)</h3>";
    exit();
}
?>

<html>
<head>
    <meta charset="UTF-8">
    <link rel="stylesheet" href="bootstrap-3.2.0-dist/css/bootstrap.css">
    <title>Show Attendance</title>
</head>

<style>
.login-panel {
    margin-top: 150px;
}
</style>

<body style="background-image: url('../images/diary-92652_1920.jpg'); background-size: cover;" class="text-center">

<div class='page-header'>
    <div class="row">
        <div class="col-md-4">
            <a href="manage-attendence.php" class="btn btn-success">Home</a>
        </div>
    </div>
</div>

<div class="container">

<h2>Attendance of class <?php echo $class; ?></h2>

<table class="table table-bordered table-hover table-striped">
<thead>
<tr>
    <th>Roll No</th>
    <th>Student Name</th>

<?php
// GET ALL DATES
$date_query = "SELECT * FROM attendances 
               WHERE rfid='$rf_id' AND class='$class' AND sub='$sub' 
               ORDER BY id ASC";

$date_result = mysqli_query($conn, $date_query);

$dates = [];
while ($row = mysqli_fetch_assoc($date_result)) {
    $dates[] = $row;
    echo "<th>".$row['date']."</th>";
}
?>
</tr>
</thead>

<tbody>

<?php
// GET STUDENTS
$student_query = "SELECT * FROM students_of_$class";
$student_result = mysqli_query($conn, $student_query);

while ($student = mysqli_fetch_assoc($student_result)) {

    $roll_no = $student['roll_no'];
    $student_name = $student['student_name'];

    echo "<tr>";
    echo "<td>$roll_no</td>";
    echo "<td>$student_name</td>";

    // LOOP EACH DATE
    foreach ($dates as $att) {

        $att_list = json_decode($att['attendence'], true);
        $status = "A";

        if (is_array($att_list) && in_array($roll_no, $att_list)) {
            $status = "P";
        }

        echo "<td>$status</td>";
    }

    echo "</tr>";
}
?>

</tbody>
</table>

</div>

</body>
</html>
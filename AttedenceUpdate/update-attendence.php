<?php
session_start();
include("database/db_conection.php");

// VALIDATE INPUT
if(isset($_GET['rf_id']) && $_GET['class'] != "" && $_GET['sub'] != ""){
    $rf_id = $_GET['rf_id'];
    $class = $_GET['class'];
    $sub   = $_GET['sub'];

    $_SESSION['RF_ID'] = $rf_id;
    $_SESSION['CLASS'] = $class;
    $_SESSION['SUB']   = $sub;
} else {
    $rf_id = $_SESSION['RF_ID'] ?? "";
    $class = $_SESSION['CLASS'] ?? "";
    $sub   = $_SESSION['SUB'] ?? "";

    if($rf_id == "" || $class == "" || $sub == ""){
        die("<h3 style='color:red'>Missing data (rf_id / class / sub)</h3>");
    }
}
?>

<!doctype html>
<html>
<head>
<title>Update Attendance</title>
<link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/4.0.0/css/bootstrap.min.css">
</head>

<body class="text-center">

<form method="POST">

<h3>Attendance Student List</h3>

<?php

// GET LAST ATTENDANCE
$query = "SELECT * FROM attendances 
WHERE rfid='$rf_id' AND class='$class' AND sub='$sub'
ORDER BY id DESC LIMIT 1";

$result = mysqli_query($conn, $query);

$attendenceList = [];

if($row = mysqli_fetch_assoc($result)){
    $date = $row['date'];
    $_SESSION['DATE'] = $date;

    $attendenceList = json_decode($row['attendence'], true);

    if(!is_array($attendenceList)){
        $attendenceList = [];
    }
} else {
    die("<h3>No attendance record found</h3>");
}

// LOAD STUDENTS
$studentsQuery = "SELECT * FROM students_of_$class";
$students = mysqli_query($conn, $studentsQuery);

$found = false;

while($row = mysqli_fetch_assoc($students)){
    $roll_no = $row['roll_no'];
    $name = $row['student_name'];

    if(in_array($roll_no, $attendenceList)){
        continue;
    }

    $found = true;
?>

<div>
<input type="checkbox" name="checklist[]" value="<?php echo $roll_no; ?>">
<?php echo $name; ?>
</div>

<?php } ?>

<?php if(!$found){ echo "<p>No remaining students</p>"; } ?>

<button type="submit" name="submit_attendence" <?php if(!$found) echo "disabled"; ?>>
Submit Attendance
</button>

</form>

</body>
</html>

<?php

// SUBMIT ATTENDANCE
if(isset($_POST['submit_attendence'])){

    $checklist = $_POST['checklist'] ?? [];

    $rf_id = $_SESSION['RF_ID'];
    $class = $_SESSION['CLASS'];
    $sub   = $_SESSION['SUB'];
    $date  = $_SESSION['DATE'];

    $query = "SELECT * FROM attendances 
    WHERE rfid='$rf_id' AND class='$class' AND sub='$sub'
    ORDER BY id DESC LIMIT 1";

    $result = mysqli_query($conn, $query);

    $attendenceList = [];

    if($row = mysqli_fetch_assoc($result)){
        $attendenceList = json_decode($row['attendence'], true);
        if(!is_array($attendenceList)){
            $attendenceList = [];
        }
    }

    foreach($checklist as $c){
        if(!in_array($c, $attendenceList)){
            $attendenceList[] = $c;
        }
    }

    $json = json_encode($attendenceList);

    $update = "UPDATE attendances SET attendence='$json'
    WHERE rfid='$rf_id' AND class='$class' AND sub='$sub' AND date='$date'";

    if(mysqli_query($conn, $update)){
        echo "<script>alert('Attendance Updated Successfully');</script>";
        echo "<script>window.location='manage-attendence.php';</script>";
    } else {
        echo "Error: " . mysqli_error($conn);
    }
}
?>
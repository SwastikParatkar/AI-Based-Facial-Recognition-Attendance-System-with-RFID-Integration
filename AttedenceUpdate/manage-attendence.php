<?php
session_start();
include("database/db_conection.php");

if (!isset($_SESSION['RF_ID'])) {
    header("Location: index.php");
    exit();
}

$rf_id = $_SESSION['RF_ID'];
?>

<html>
<head lang="en">
    <meta charset="UTF-8">
    <link rel="stylesheet" href="bootstrap-3.2.0-dist/css/bootstrap.css">
    <title>Manage Attendance</title>
</head>

<style>
.login-panel {
    margin-top: 150px;
}
</style>

<body style="background-image: url('../images/diary-92652_1920.jpg'); background-size: cover;">

<div class="container">
    <div class="row">
        <div class="col-md-4 col-md-offset-4">
            <div class="login-panel panel panel-primary">
                <div class="panel-heading">
                    <h3 class="panel-title">Manage Attendance</h3>
                </div>

                <div class="panel-body">

<?php
$query = "SELECT * FROM teachers WHERE rf_id='$rf_id'";
$result = mysqli_query($conn, $query);

if ($row = mysqli_fetch_assoc($result)) {

    $class1 = $row['class1'];
    $sub1   = $row['sub1'];
?>

    <!-- UPDATE BUTTON -->
    <a href="update-attendence.php?rf_id=<?php echo $rf_id; ?>&class=<?php echo $class1; ?>&sub=<?php echo $sub1; ?>" 
       class="btn btn-warning btn-block">
       Update <?php echo $class1 . " / " . $sub1; ?>
    </a>

    <!-- SHOW BUTTON -->
    <a href="show-attendence.php?rf_id=<?php echo $rf_id; ?>&class=<?php echo $class1; ?>&sub=<?php echo $sub1; ?>" 
       class="btn btn-success btn-block">
       Show <?php echo $class1 . " / " . $sub1; ?>
    </a>

<?php
} else {
    echo "<div class='alert alert-danger'>No teacher data found</div>";
}
?>

    <a href="log-out.php" class="btn btn-info btn-block">Log Out</a>

                </div>
            </div>
        </div>
    </div>
</div>

</body>
</html>
<?php

// Database connection
include("database/db_conection.php");

// Include Student class
require "Student.php";

// Check POST data
if(isset($_POST['class_name'])){

    $class_name = $_POST['class_name'];

    // Query
    $query = "SELECT * FROM `students_of_$class_name`";

    // Run query
    $result = mysqli_query($conn, $query);

    // Check if query failed
    if(!$result){
        echo json_encode(["error" => "Query failed"]);
        exit();
    }

    $students = array();

    // Fetch data
    while($row = mysqli_fetch_assoc($result)){

        $roll_no      = $row['roll_no'];
        $student_name = $row['student_name'];
        $image_name   = $row['image_name'];

        // Create Student object
        $mStudent = new Student(null, $roll_no, $student_name, $image_name);

        $students[] = $mStudent;
    }

    // Return JSON
    echo json_encode($students);
}
else{
    echo json_encode(["error" => "No class_name received"]);
}

?>
# face_recog.py
import cv2, sys, numpy, os
import requests
import json
import datetime

# Configuration
CLASS_ROOM = "BCA"  # Match the database class name
SUBJECT_NAME = "C Programming"  # Match database subject

date_format = '%d-%m-%Y/%H:%M:%S'
today_date_and_time = None

try:
    date_string = sys.argv[1]
    date_obj = datetime.datetime.strptime(date_string, date_format)
    print("Time:")
    print(date_obj.time())
    today_date_and_time = date_obj
except ValueError:
    print("Incorrect date format, should be DD-MM-YYYY/HH:MM:SS")
    sys.exit(0)

host = 'http://localhost:8081/AttedenceUpdate/'

class Student:
    def __init__(self, rollNo, name, imagePath):
        self.rollNo = rollNo
        self.name = name
        self.imagePath = imagePath

class RfIdResponse:
    def __init__(self, className, subName, teacherName, teacherEmail):
        self.className = className
        self.subName = subName
        self.teacherName = teacherName
        self.teacherEmail = teacherEmail

def getClassData(rf_id, currentTime):
    request_url = host + 'get-class-for-attendence.php'
    request_data = {'rf_id': rf_id, 'time': currentTime}
    print("Request :", request_data)
    request_result = requests.post(request_url, request_data)
    print("Request Result :", request_result.text)
    rmfIdResponse = json.loads(request_result.text)
    myfIdResponse = RfIdResponse(rmfIdResponse['className'], rmfIdResponse['subName'], 
                                 rmfIdResponse['teacherName'], rmfIdResponse['teacherEmail'])
    return myfIdResponse

def getStudentOfClass(class_name):
    students_list_request = host + 'get-students-of-class.php'
    request_data = {"class_name": class_name}
    print("Request :", request_data)
    result_list = requests.post(students_list_request, request_data)
    print("Request Result :", result_list.text)
    students_obj = json.loads(result_list.text)
    students = []
    for student_obj in students_obj:
        mStudent = Student(student_obj['rollNo'], student_obj['name'], student_obj['imagePath'])
        students.append(mStudent)
    return students

def getRollNoFromStudent(students, face):
    for student in students:
        if student.imagePath == face:
            return student.rollNo
    return -1

def submitAttendance(class_room, sub, rfid, date, attendence):
    attedence_submit_request = host + 'submit-attendence-for-python.php'
    request_data = {
        "class": class_room,
        "sub": sub,
        "rfid": "FACE_ONLY",
        "date": date,
        "attendence": attendence
    }
    print("Request :", request_data)
    result_list = requests.post(attedence_submit_request, request_data)
    print("Request Result :", result_list.text)

def submitLogRequest(className, date, attedence):
    registration_url = host + 'attendence_request_python.php'
    print("Start:")
    registration_data = {
        'submit_attedence': 'Dummy',
        'class_name': className,
        'date': date,
        'attedence': json.dumps(attedence)
    }
    print(registration_data)
    result_registration = requests.post(registration_url, registration_data)
    print(result_registration.text)

def getFacesFromImageProcessing():
    size = 2
    fn_haar = 'haarcascade_frontalface_default.xml'
    fn_dir = 'att_faces'

    print('Training...')
    capture = False
    faces_name = []

    (images, lables, names, id) = ([], [], {}, 0)

    for (subdirs, dirs, files) in os.walk(fn_dir):
        for subdir in dirs:
            names[id] = subdir
            subjectpath = os.path.join(fn_dir, subdir)

            for filename in os.listdir(subjectpath):
                f_name, f_extension = os.path.splitext(filename)
                if f_extension.lower() not in ['.png', '.jpg', '.jpeg', '.gif', '.pgm']:
                    print("Skipping " + filename + ", wrong file type")
                    continue
                path = subjectpath + '/' + filename
                lable = id

                images.append(cv2.imread(path, 0))
                lables.append(int(lable))
            id += 1

    (im_width, im_height) = (112, 92)
    (images, lables) = [numpy.array(lis) for lis in [images, lables]]

    model = cv2.face.LBPHFaceRecognizer_create()
    model.train(images, lables)

    haar_cascade = cv2.CascadeClassifier(fn_haar)
    webcam = cv2.VideoCapture(0)
    
    while True:
        rval = False
        while not rval:
            (rval, frame) = webcam.read()
            if not rval:
                print("Failed to open webcam. Trying again...")

        frame = cv2.flip(frame, 1, 0)
        
        if capture:
            capture = False
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            mini = cv2.resize(gray, (int(gray.shape[1] / size), int(gray.shape[0] / size)))
            faces = haar_cascade.detectMultiScale(mini)
            
            for i in range(len(faces)):
                face_i = faces[i]
                (x, y, w, h) = [v * size for v in face_i]
                face = gray[y:y + h, x:x + w]
                face_resize = cv2.resize(face, (im_width, im_height))
                
                prediction = model.predict(face_resize)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)

                # ✅ FIXED INDENTATION HERE
                if prediction[1] < 120:
                    name = names[prediction[0]]
                    if name not in faces_name:
                        faces_name.append(name)
                    print('%s - %.0f' % (name, prediction[1]))
                    cv2.putText(frame, '%s - %.0f' % (name, prediction[1]),
                                (x - 10, y - 10), cv2.FONT_HERSHEY_PLAIN, 1, (0, 255, 0))
                else:
                    cv2.putText(frame, 'not recognized',
                                (x - 10, y - 10), cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 255))

        cv2.imshow('Click & Press C to capture', frame)
        
        Key = cv2.waitKey(1)
        if Key == 27:
            cv2.destroyAllWindows()
            break
        elif Key & 0xFF == ord('C') or Key & 0xFF == ord('c'):
            print("Capture True")
            faces_name = []
            capture = True
        elif Key & 0xFF == ord('D') or Key & 0xFF == ord('d'):
            print("Done")
            capture = True
            cv2.destroyAllWindows()
            return faces_name

if __name__ == "__main__":
    print("Face Attendance System Started")

    DATE = today_date_and_time

    # Step 1: Get students directly (no RFID)
    students = getStudentOfClass(CLASS_ROOM)
    print("Students Loaded:", students)

    # Step 2: Capture faces
    faces = getFacesFromImageProcessing()
    print("Detected Faces:", faces)

    attendence = []

    # Step 3: Match faces with students
    if students is not None:
        for face in faces:
            rollNo = getRollNoFromStudent(students, face)
            if rollNo != -1:
                attendence.append(rollNo)

    print("ATTENDANCE:", attendence)

    # Step 4: Submit attendance
    if len(attendence) < 1:
        print("No students detected. Attendance not submitted.")
    else:
        submitAttendance(
            CLASS_ROOM,
            SUBJECT_NAME,
            "FACE_ONLY",
            today_date_and_time.date(),
            json.dumps(attendence)
        )
import cv2, sys, numpy, os
import requests
import json
import datetime

# ================= CONFIG =================
CLASS_ROOM = "BCA"
host = 'http://localhost:8081/ai-rfid-facial-attendance-platform-main/AttedenceUpdate/'

# ================= DATE =================
date_format = '%d-%m-%Y/%H:%M:%S'
today_date_and_time = None

try:
    date_string = sys.argv[1]
    date_obj = datetime.datetime.strptime(date_string, date_format)
    today_date_and_time = date_obj
except:
    print("Use format: DD-MM-YYYY/HH:MM:SS")
    sys.exit(0)

# ================= STUDENT CLASS =================
class Student:
    def __init__(self, rollNo, name, imagePath):
        self.rollNo = rollNo
        self.name = name
        self.imagePath = imagePath

# ================= GET STUDENTS =================
def getStudentOfClass(class_name):
    url = host + 'get-students-of-class.php'
    data = {"class_name": class_name}

    response = requests.post(url, data)
    print("DEBUG:", response.text)
    students_json = json.loads(response.text)

    students = []
    for s in students_json:
        students.append(Student(s['rollNo'], s['name'], s['imagePath']))

    return students

# ================= MATCH FACE =================
def getRollNoFromStudent(students, face):
    for student in students:
        if student.imagePath == face:
            return student.rollNo
    return -1

# ================= SUBMIT ATTENDANCE =================
def submitAttendance(class_room, date, attendance):
    url = host + 'submit-attendence-for-python.php'

    data = {
        "class": class_room,
        "sub": "Subject",
        "rfid": "FACE_ONLY",
        "date": date,
        "attendence": json.dumps(attendance)
    }

    print("Sending:", data)
    response = requests.post(url, data)
    print("Server Response:", response.text)

# ================= FACE RECOGNITION =================
def getFacesFromImageProcessing():
    size = 2
    fn_haar = 'haarcascade_frontalface_default.xml'
    fn_dir = 'att_faces'
    global cv2
    print("Training model...")

    images, labels, names = [], [], {}
    id = 0

    for (subdirs, dirs, files) in os.walk(fn_dir):
        for subdir in dirs:
            names[id] = subdir
            subjectpath = os.path.join(fn_dir, subdir)

            for filename in os.listdir(subjectpath):
                path = subjectpath + '/' + filename
                images.append(cv2.imread(path, 0))
                labels.append(id)

            id += 1

    images = numpy.array(images)
    labels = numpy.array(labels)


    model = cv2.face.LBPHFaceRecognizer_create()
    model.train(images, labels)

    haar_cascade = cv2.CascadeClassifier(fn_haar)
    webcam = cv2.VideoCapture(0)

    detected_faces = []


    print("Press 'C' to capture, 'D' to finish")

    while True:
        ret, frame = webcam.read()
        frame = cv2.flip(frame, 1)

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        mini = cv2.resize(gray, (gray.shape[1] // size, gray.shape[0] // size))

        faces = haar_cascade.detectMultiScale(mini)

        for (x, y, w, h) in faces:
            x, y, w, h = x * size, y * size, w * size, h * size

            face = gray[y:y+h, x:x+w]
            face_resize = cv2.resize(face, (112, 92))

            prediction = model.predict(face_resize)

            if prediction[1] < 120:
                name = names[prediction[0]]

                if name not in detected_faces:
                    detected_faces.append(name)

                cv2.putText(frame, name, (x, y-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
            else:
                cv2.putText(frame, "Unknown", (x, y-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

            cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)

        cv2.imshow("Face Attendance", frame)

        key = cv2.waitKey(1)

        if key == 27:  # ESC
            break
        elif key == ord('d') or key == ord('D'):
            break

    webcam.release()
    cv2.destroyAllWindows()

    return detected_faces

# ================= MAIN =================
if __name__ == "__main__":
    print("Face Attendance System Started")

    students = getStudentOfClass(CLASS_ROOM)
    print("Students Loaded")

    faces = getFacesFromImageProcessing()
    print("Detected Faces:", faces)

    attendance = []

    for face in faces:
        roll = getRollNoFromStudent(students, face)
        if roll != -1:
            attendance.append(roll)

    print("Final Attendance:", attendance)

    if len(attendance) > 0:
        submitAttendance(CLASS_ROOM, today_date_and_time.date(), attendance)
    else:
        print("No attendance recorded")
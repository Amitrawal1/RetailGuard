import cv2
from ultralytics import YOLO

def main():
    # Load the YOLOv8 model (this will automatically download the lightweight 'nano' model if not present)
    model = YOLO('yolov8n.pt')

    # Open the default webcam
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print("Starting video stream. Press 'q' to exit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to capture image.")
            break

        # Run YOLOv8 inference on the frame
        results = model(frame, stream=True, verbose=False)

        person_detected = False

        for result in results:
            boxes = result.boxes
            for box in boxes:
                # Get the class ID
                cls_id = int(box.cls[0])
                class_name = model.names[cls_id]

                # Check if the detected object is a person
                if class_name == 'person':
                    person_detected = True

            # Visualize the results on the frame
            annotated_frame = result.plot()

            # Display the annotated frame
            cv2.imshow("RetailGuard - Camera Feed", annotated_frame)
            
        if person_detected:
            print("Alert: Person detected!")

        # Break the loop if 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the webcam and close windows
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
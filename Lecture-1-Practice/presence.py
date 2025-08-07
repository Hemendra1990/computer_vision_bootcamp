import cv2 as cv

cap = cv.VideoCapture(0);

if not cap.isOpened():
    print("Error: Could not open video capture.")
    exit(1)

frames = []
gap= 5
count = 0

# keep on capturing frames until 'q' is pressed
while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    grey = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    frames.append(grey)

    if len(frames) >  gap + 1:
        frames.pop(0)
    
    cv.putText(grey, f"frame count {count}", (50, 50), cv.FONT_HERSHEY_SIMPLEX, 2, (0,255,0), 2)

    if len(frames) > gap:
        diff = cv.absdiff(frames[0], frames[-1]) # image difference
        _, thresh = cv.threshold(diff, 30, 255, cv.THRESH_BINARY)
        contours, _ = cv.findContours(thresh, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

        for contour in contours:
            if cv.contourArea(contour) < 5000:
                continue
            x, y, w, h = cv.boundingRect(contour)
            cv.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        motion = any(cv.contourArea(contour) > 5000 for contour in contours)
        if motion:
            cv.putText(frame, "Motion Detected!", (10, 60), cv.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            cv.imwrite(f'motion_detected{count}.jpg', frame)
        else:
            cv.putText(frame, "No Motion", (10, 60), cv.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

        cv.imshow('Motion Detection', frame)

        count += 1

    if cv.waitKey(1) & 0xFF == ord('q'):
        break
    


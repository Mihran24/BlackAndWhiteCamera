import cv2

def canny_edge_detection(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    blurred = cv2.GaussianBlur(src=gray, ksize=(3,5), sigmaX=0.5)
    edges = cv2.Canny(blurred, 70, 135)

    return blurred, edges
def main():
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            print('Image Not Captured')
            break

        blurred, edges = canny_edge_detection(frame)


        cv2.imshow("Blurred", blurred)
        cv2.imshow("Edges", edges)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
if __name__=='__main__':
    main()
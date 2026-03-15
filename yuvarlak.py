import cv2
import numpy as np

cap = cv2.VideoCapture(0) # 0 varsayılan kamera

clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)) #Kontrastı tanımla

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) # Daha hızlı ve doğru olması için gri tonlamaya çevir
    
    gray = clahe.apply(gray) #Kontrastı arttır
    
    blurred = cv2.medianBlur(gray, 7) # Gürültüyü blurla

    #Daire Tespiti
    circles = cv2.HoughCircles(
        blurred, 
        cv2.HOUGH_GRADIENT, 
        dp=1.2,          # Çözünürlük oranı
        minDist=100,      # Daireler arası min mesafe
        param1=50,       # Kenar algılama eşiği
        param2=100,       # Hassasiyet
        minRadius=10,    # Dairenin min ve max büyüklüğü
        maxRadius=200
    )

    # Görselleştirme
    if circles is not None:
        circles = np.uint16(np.around(circles))
        for i in circles[0, :]:
            # Dış çember (Yeşil)
            cv2.circle(frame, (i[0], i[1]), i[2], (0, 255, 0), 3)
            # Merkez noktası (Kırmızı)
            cv2.circle(frame, (i[0], i[1]), 2, (0, 0, 255), 3)

    cv2.imshow('Su Alti Daire Tespit (q ile kapat)', frame) #Ekranda göster

    if cv2.waitKey(20) & 0xFF == ord('q'): # q tuşu ile kapat
        break

cap.release()
cv2.destroyAllWindows()
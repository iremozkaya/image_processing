import numpy as np
import cv2

img=cv2.imread(r"C:\Users\LENOVO\Downloads\1_org_zoom.webp")
gri=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
gri=np.float32(gri)
corner=cv2.goodFeaturesToTrack(gri,100,0.01,5)
corner=np.intp(corner)

for c in corner:
    x,y=c.ravel()

    cv2.circle(img,(x,y),5,(255,0,0),-1)

cv2.imshow("corners",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("code succesfully ended.")
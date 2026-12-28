import cv2,glob,numpy as np
g=lambda k:cv2.imread(glob.glob(f'/tmp/claude-tool-results/*/*{k}*.jpg')[0])
for n,a,b in((1,'1798381690736-locf0f','1798381690736-5rakua'),(2,'1798381904312-142so9','1798381904312-b7uooq')):
    A,B=g(a),g(b);I=np.full((864,1536,3),255,np.uint8);I[:695]=A;I[400:]=B[231:];cv2.imwrite(f'gem{n}.png',I)

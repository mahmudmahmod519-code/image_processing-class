from enum import Enum
import matplotlib.pylab as plt
import matplotlib.pyplot as plt2
from google.colab.patches import cv2_imshow
import cv2
import numpy as np
import pandas as pd
from glob import glob
from numpy import square, sqrt, array
from scipy.ndimage import convolve

class Image_process:

  class Mode(Enum):
    NEGATIVE_MODE=-1
    SHRINK_MODE=0
    # SLID_MODE=1
    BULR_MODE=1
    STRITCH_MODE=2
    DAREKER_MODE=3
    WHITER_MODE=4
    GRAY_MODE=5

  def __custome_kernal(self,matrix_filter,dpeth=cv2.CV_64F):
    if self.dev_env==False:
      print("sorry but image must by gray")
      return -1

    return cv2.filter2D(src=self.__src,ddepth=dpeth,kernel=matrix_filter)
  

  def __init__(self,src,for_dev=False):
    if(for_dev):
      self.dev_env=True
      self.__src=cv2.imread(src,cv2.IMREAD_GRAYSCALE)
    else:
      self.dev_env=False
      self.__src=cv2.imread(src)

  def show_image(self):
    cv2_imshow(self.__src)



  def image_filter_mode(self,mode):
    if(mode==self.Mode.NEGATIVE_MODE.value):
      self.__src=255-self.__src
    elif(mode==self.Mode.SHRINK_MODE.value):
      self.__src=cv2.convertScaleAbs(self.__src,alpha=.5,beta=0)

    elif(mode==self.Mode.STRITCH_MODE.value):
      self.__src=cv2.convertScaleAbs(self.__src,alpha=1.5,beta=0)

    elif(mode==self.Mode.WHITER_MODE.value):
      self.__src=cv2.convertScaleAbs(self.__src,alpha=1,beta=50)

    elif(mode==self.Mode.DAREKER_MODE.value):
      self.__src=cv2.convertScaleAbs(self.__src,alpha=1,beta=-50)

    elif(mode==self.Mode.BULR_MODE.value):
      self.__src=cv2.blur(self.__src,(10,20))
      # self.__src=cv2.GaussianBlur(self.__src,(7,7),0)

    elif(mode==self.Mode.GRAY_MODE.value):
      self.__src=cv2.cvtColor(self.__src,cv2.COLOR_RGB2GRAY)


  def draw_histogram(self):
    plt2.figure(figsize=(8,8))
    plt2.xlim((0,255))

    if(self.dev_env):
      histogram=cv2.calcHist([self.__src],[0],None,[256],[0,256])#gray
      plt2.plot(histogram)
    else:
      for i,col in enumerate(['r','g','b']):
        histogram=cv2.calcHist([self.__src],[i],None,[256],[0,256])
        plt2.plot(histogram,color=col)

    plt2.show()

  # edge detection section

  def ropert(self,x=False,y=False):
    if self.dev_env==False:
      print("sorry but image must by gray")
      return -1

    # as type float65 for depth
    matrix=self.__src.astype(np.float64)

    v=array([[0,1],[-1,0]])
    h=array([[1,0],[0,-1]])

    Gx=convolve(matrix,v)
    Gy=convolve(matrix,h)

    if(x==True and y==False):
      G=Gx
    elif(x==False and y==True):
      G=Gy
    else:
      G=sqrt(square(Gx)+square(Gy))

    cv2_imshow(G)

    return G


  def sobel(self,x=False,y=False):
    if self.dev_env==False:
      print("sorry but image must by gray")
      return -1

    # by equation
    # Gy=self.__custome_kernal(array([[1,2,1],[0,0,0],[-1,-2,-1]]))
    # Gx=self.__custome_kernal(array([[1,0,-1],[2,0,-2],[1,0,-1]]))

    #by build in function
    Gx=cv2.Sobel(self.__src,ddepth=cv2.CV_64F,dx=1,dy=0)

    Gy=cv2.Sobel(self.__src,ddepth=cv2.CV_64F,dx=0,dy=1)

    if(x==True and y==False):
      G=Gx
    elif(x==False and y==True):
      G=Gy
    else:
      G=sqrt(square(Gx)+square(Gy))

    cv2_imshow(G)
    return G


  def prewitt(self,x=False,y=False):
    if self.dev_env==False:
      print("sorry but image must by gray")
      return -1

    Gx=self.__custome_kernal(array([[1,0,-1],[1,0,-1],[1,0,-1]]))

    Gy=self.__custome_kernal(array([[-1,-1,-1],[0,0,0],[1,1,1]]))

    if(x==True and y==False):
      G=Gx
    elif(x==False and y==True):
      G=Gy
    else:
      G=sqrt(square(Gx)+square(Gy))

    cv2_imshow(G)

    return G

  def lablacian(self):
    if self.dev_env==False:
      print("sorry but image must by gray")
      return -1

    matrix=cv2.Laplacian(self.__src,ddepth=cv2.CV_64F)
    cv2_imshow(matrix)
    return matrix




  ##################smoothing section


  def kirsch(self,diraction='all'):
    if self.dev_env==False:
      print("sorry but image must by gray")
      return -1
    # Gy=self.__custome_kernal(array([[5,3,-3],[5,0,-3],[5,-3,-3]]))
    # Gy=self.__custome_kernal(array([[-3,3,3],[-3,0,3],[-3,-3,-3]]))
    Gw=self.__custome_kernal(array([[3,3,3],[3,0,3],[-5,-5,-5]]))
    Gd=self.__custome_kernal(array([[-5,3,3],[-5,0,3],[-5,3,3]]))
    Gl=self.__custome_kernal(array([[5,-3,-3],[5,0,-3],[5,-3,-3]]))
    Gs=self.__custome_kernal(array([[-3,-3,-3],[-3,0,-3],[5,5,5]]))

    if(diraction=='n'):
      G=Gw
    elif(diraction=='l'):
      G=Gl
    elif(diraction=='r'):
      G=Gd
    elif(diraction=='s'):
      G=Gs
    elif(diraction=='nl'):
      G=sqrt(square(Gw)+square(Gl))
    elif(diraction=='sl'):
      G=sqrt(square(Gs)+square(Gl))
    elif(diraction=='nr'):
      G=sqrt(square(Gw)+square(Gd))
    elif(diraction=='sr'):
      G=sqrt(square(Gs)+square(Gd))
    else:
      G=sqrt(square(Gw)+square(Gs)+square(Gd)+square(Gl))

    cv2_imshow(G)

    return G

  def canny_edge(self):
    if self.dev_env==False:
      print("sorry but image must by gray")
      return -1
    
    matrix=cv2.Canny(self.__src,100,200)
    cv2_imshow(matrix)
    return matrix
    
  def high_pass_filter(self):
    if self.dev_env==False:
      print("sorry but image must by gray")
      return -1
    
    # this
    # kernel=np.array([[0, -1, 0],
    #   [-1, 4, -1],
    #   [0, -1, 0]])
    
    #or this
    kernel = np.array([[-1, -1, -1],
                   [-1,  8, -1],
                   [-1, -1, -1]])
    matrix=cv2.filter2D(self.__src,cv2.CV_64F,kernel)
    cv2_imshow(matrix)
    return matrix

  def medianBlur(self):
    if self.dev_env==False:
      print("sorry but image must by gray")
      return -1

    matrix=cv2.medianBlur(self.__src,5)
    cv2_imshow(matrix)
    return matrix


    
# imagePath="/content/Screenshot 2024-06-08 225155.png"
imagePath="/content/download.jfif"

image1=Image_process(imagePath,True)
imageOrigin=Image_process(imagePath,False)


cv2_imshow(cv2.boxFilter(cv2.imread(imagePath),cv2.CV_64F,(5,5)))


# add iteration on image by filter
src=cv2.imread(imagePath)
for i in range(2):
  src=cv2.medianBlur(src,5)
cv2_imshow(src)

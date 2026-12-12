LuxeImage AI models. The phone app downloads the big ones the first time a feature needs them
(AI Erase, Sky masks, People) and checks each against the SHA-256 below before using it.
They run on the device; no photo is uploaded.

migan_512.onnx   AI Erase. MI-GAN (Picsart AI Research), MIT License.
                 https://github.com/Picsart-AI-Research/MI-GAN
u2netp.onnx      Subject / Background masks. U2-Net-p (Qin et al.), Apache License 2.0.
                 https://github.com/xuebinqin/U-2-Net (ONNX export from danielgatis/rembg)
deeplab_ade.onnx Sky masks. DeepLab v3 MobileNet v2, ADE20K (TensorFlow Models), Apache License 2.0.
                 https://github.com/tensorflow/models/tree/master/research/deeplab
face_detection_yunet_2023mar.onnx   People (finding faces). YuNet (OpenCV Zoo), MIT License.
                 https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
face_recognition_sface_2021dec.onnx People (telling faces apart). SFace (OpenCV Zoo), Apache License 2.0.
                 https://github.com/opencv/opencv_zoo/tree/main/models/face_recognition_sface

SHA-256:
76229141276e81733aad34987c13d65cfe75bf2b126020c593e059d8a6a2979b  deeplab_ade.onnx
8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4  face_detection_yunet_2023mar.onnx
0ba9fbfa01b5270c96627c4ef784da859931e02f04419c829e83484087c34e79  face_recognition_sface_2021dec.onnx
d0c4eb7020010d3c5b9f1d7bee1283170ad81a1ee87cab4aac6b182f3fa900f5  migan_512.onnx
309c8469258dda742793dce0ebea8e6dd393174f89934733ecc8b14c76f4ddd8  u2netp.onnx

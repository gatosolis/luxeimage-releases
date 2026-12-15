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

Downloadable AI tools (LuxeImage 1.11.0; desktop and phone download these on first use):
depth_anything_v2_small_q8.onnx  Depth blur, 3D photo. Depth Anything V2 Small (TikTok/HKU), Apache License 2.0.
                 https://github.com/DepthAnything/Depth-Anything-V2 (ONNX from fabio-sim/Depth-Anything-ONNX;
                 functions inlined, weights stored as 8-bit by LuxeImage)
realesr_general_x4v3.onnx  Upscale, Fix blur. Real-ESRGAN general x4v3 (Xintao Wang et al.), BSD 3-Clause License.
                 https://github.com/xinntao/Real-ESRGAN (converted to ONNX by LuxeImage)
clip_vit_b32_visual_q8.onnx, clip_vit_b32_textual_q8.onnx, clip_merges.txt
                 Search by description. CLIP ViT-B/32 (OpenAI), MIT License. https://github.com/openai/CLIP
                 (ONNX from Jina AI clip-as-service; weights stored as 8-bit by LuxeImage; merges from the CLIP BPE vocabulary)
ppocr_v4_det.onnx, ppocr_v4_rec.onnx  Copy text. PP-OCRv4 (PaddlePaddle), Apache License 2.0.
                 https://github.com/PaddlePaddle/PaddleOCR (ONNX from RapidAI/RapidOCR)

SHA-256:
d308b7377a8ceaa9707a21614fe8c831b9196e197b7aeb69833359362907af02  clip_merges.txt
69cb054283ce5072cb2f3670105e688354f692f0aaa2ffe35e1fc0875d6f4910  clip_vit_b32_textual_q8.onnx
958e5a213a9b94505a27c5797ad994494d2b2ea9730844b2389063b22fde59c1  clip_vit_b32_visual_q8.onnx
76229141276e81733aad34987c13d65cfe75bf2b126020c593e059d8a6a2979b  deeplab_ade.onnx
b9f697b5fe37e231b90bc77c01214899df2026d000eb392725a3236990f1ed43  depth_anything_v2_small_q8.onnx
8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4  face_detection_yunet_2023mar.onnx
0ba9fbfa01b5270c96627c4ef784da859931e02f04419c829e83484087c34e79  face_recognition_sface_2021dec.onnx
d0c4eb7020010d3c5b9f1d7bee1283170ad81a1ee87cab4aac6b182f3fa900f5  migan_512.onnx
d2a7720d45a54257208b1e13e36a8479894cb74155a5efe29462512d42f49da9  ppocr_v4_det.onnx
48fc40f24f6d2a207a2b1091d3437eb3cc3eb6b676dc3ef9c37384005483683b  ppocr_v4_rec.onnx
1499e5797fdea15e77d0885d10029a90f86ae2f3f7cf77c0881e871bc41299db  realesr_general_x4v3.onnx
309c8469258dda742793dce0ebea8e6dd393174f89934733ecc8b14c76f4ddd8  u2netp.onnx

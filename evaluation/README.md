# Detection metric evidence (YOLOv8n)

From the committed results.csv (epoch 50): precision 0.95074, recall 0.94166, mAP@0.50 0.96720, mAP@0.50:0.95 0.80262. Reproduce the extraction:

    python evaluation/summarize_detection.py
    python -m unittest discover -s evaluation -v

The training notebook separately shows 4,737 training images (four class counts 1,153, 1,449, 711, 1,424) and 512 validation images (136, 140, 100, 136). The saved best-checkpoint validation summary reports 512 images and 554 annotated instances, with precision 0.951, recall 0.943, mAP50 0.967 and mAP50-95 0.803 (rounded). These are historical validation outputs, not new inference on the original dataset. The saved model uses yolov8n.pt, 50 epochs, batch 16 and 640-pixel input. Optimizer is auto according to args.yaml.

mAP averages class average precision across the precision-recall curve using the indicated IoU threshold(s). Neither mAP, precision, nor per-box confidence is image-level classification accuracy. The dataset also has a labeled No Tumor category; absence of a detected box cannot establish absence of disease. The older 44,000 MRI / 91% CNN classification claim requires the earlier independent classification dataset and evaluation records, not this detection notebook.

The UI now labels per-box score as model confidence and does not interpret missing boxes as absence of tumors. This prototype is not a clinical tool. The Python source was syntax-checked; the full Streamlit/Ultralytics application and GPU validation were not rerun.

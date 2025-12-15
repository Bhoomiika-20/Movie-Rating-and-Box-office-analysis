@echo off
echo Starting Movie Analysis Dashboard...
echo.
echo Make sure you have:
echo 1. Generated the dataset (python generate_dataset.py)
echo 2. Trained the model (python train_model.py)
echo.
echo Starting server...
python app.py
pause


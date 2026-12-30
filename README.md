# ADS_NLP
NLP exam group: ***Andreas Møldrup Holst*** (au717956@uni.au.dk), ***Denitsa Delyanova Pehlivanova*** (au743935@uni.au.dk) & ***Sara Røeder Nielsen*** (au736627@uni.au.dk).
## About
This is a Github repository containing all code for the exam for the course ***Natural Language Processing E26*** on the Cognitive Science master at Aarhus University.
## Project Overview
The repository is structured as such:
Folder/File | Description |
--- | --- |
`0_descriptive_analysis` | *Contains the complete code for the initial preprocessing of the raw data and the decriptive analysis* |
`1_change_point_detection` | *Contains the complete code for the change point detection analysis* |
`2_topic_modeling` | *Contains the complete code for the topic modeling analysis* |
`3_linguistic_analysis` | *Contains the complete code for the linguistic analysis and the anovas* |
`data` | *Empty folder for placing the raw data and the processed clean data used for the analyses* |
`figures` | *Contains all computed figures and plots* |
`requirements.txt` | *Contains all required versions of the packages for the analyses* |
`setup.sh` | *Contains code for the environment* |
## Technical Requirements
The analysis was run via Python 1.146.0 (UCloud). 

*Please note that the analyses were computionally intensive and were run on UCloud using the following machines types:*

  - For the `0_descriptive_analysis` we used 32 CPU.

  - For the `1_change_point_detection_analysis` and `2_topic_modeling_analysis` we used 1/7 GPU for the embeddings and 128 CPU for the analysis.

  - For the `3_linguistic_analysis` we used 128 CPU.

## Paths/Folders
Prior to running the code please add the following empty folders for the exsisting paths to work as intended:

  - Add a `data` folder and store the raw data and the preprocessed data
  - Add two seperate `embeddings` folder in the `1_change_point_detection_analysis` and `2_topic_modeling_analysis`
  - Add a `lexicons` folder in the `3_linguistic_analysis` folder and store the two lexicons

## Setup
Prior to running the code, download the complete dataset and place it in the `data` folder: 
https://www.kaggle.com/datasets/aryansingh0909/nyt-articles-21m-2000-present

Prior to running the code, download the two lexicons and place them in the `lexicons` folder within the `3_linguistic_analysis` folder for the linguistic analysis:

  - **NRC VAD v1**: https://saifmohammad.com/WebPages/nrc-vad.html

  - **NRC Emotion Intensity**: https://saifmohammad.com/WebPages/AffectIntensity.htm

Prior to running the code, run the command below to create a virtual environment (`venv`) and install necessary packages within it:
```python
bash setup.sh
```

## Usage
To activate the environment you can type specify the script's path in the terminal:
```python
# activate env
source .venv/bin/activate

# quit env
deactivate
```
## Acknowledgements
Special thanks to *Aryan Singh* (https://www.kaggle.com/aryansingh0909) and the *New York Times* for scrabbing and publishing the complete dataset under the CC0: public domain license.

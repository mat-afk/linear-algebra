#!/bin/bash

python test_client.py -e .0 < text0.txt > text0_encoded_no_errors.txt
python test_client.py -e .01 < text0.txt > text0_encoded_.01.txt
cat text0_encoded_no_errors.txt text0_encoded_.01.txt | python test_client.py -c
python test_client.py -p < text0_encoded_.01.txt > text0_tmp.txt
diff text0.txt text0_tmp.txt
python test_client.py -d < text0_encoded_.01.txt > text0_tmp.txt
diff text0.txt text0_tmp.txt
python test_client.py -e .0 < text1.txt > text1_encoded_no_errors.txt
python test_client.py -e .01 < text1.txt > text1_encoded_.01.txt
cat text1_encoded_no_errors.txt text1_encoded_.01.txt | python test_client.py -c
python test_client.py -p < text1_encoded_.01.txt > text1_tmp.txt
diff text1.txt text1_tmp.txt
python test_client.py -d < text1_encoded_.01.txt > text1_tmp.txt
diff text1.txt text1_tmp.txt
python test_client.py -e .0 < text2.txt > text2_encoded_no_errors.txt
python test_client.py -e .0005 < text2.txt > text2_encoded_.0005.txt
cat text2_encoded_no_errors.txt text2_encoded_.0005.txt | python test_client.py -c
python test_client.py -p < text2_encoded_.0005.txt > text2_tmp.txt
diff text2.txt text2_tmp.txt
python test_client.py -d < text2_encoded_.0005.txt > text2_tmp.txt
diff text2.txt text2_tmp.txt

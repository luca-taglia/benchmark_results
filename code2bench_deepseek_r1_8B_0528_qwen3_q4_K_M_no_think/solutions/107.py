from typing import List

def validate_and_extract_os_classifiers(classifiers: List[str]) -> List[str]:
    valid_prefixes = ['Microsoft Windows', 'POSIX Linux', 'OS Independent']
    extracted_os = []
    for classifier in classifiers:
        if classifier.startswith('Operating System :: ') and classifier[len('Operating System :: '):].strip() in valid_prefixes:
            extracted_os.append(classifier[len('Operating System :: '):].strip())
    return extracted_os
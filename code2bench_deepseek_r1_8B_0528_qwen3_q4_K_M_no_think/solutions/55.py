def get_gpu_num(model_name: str) -> int:
    gpu_mapping = {
        10: ['10b', '10b-ga', '10b-gaudi'],
        8: ['8b', '8b-ga', '8b-gaudi'],
        6: ['6b', '6b-ga', '6b-gaudi'],
        4: ['4b', '4b-ga', '4b-gaudi'],
        2: ['2b', '2b-ga', '2b-gaudi'],
        1: ['1b', '1b-ga', '1b-gaudi']
    }
    model_name = model_name.lower()
    for num_gpus, keywords in sorted(gpu_mapping.items(), reverse=True):
        for keyword in keywords:
            if keyword in model_name:
                return num_gpus
    return 8
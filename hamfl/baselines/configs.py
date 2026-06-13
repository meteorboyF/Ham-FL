BASELINE_CONFIGS = {
    "fedavg": {"type": "sync", "description": "FedAvg scaffold"},
    "fedprox": {"type": "sync", "mu": 0.01, "description": "FedProx scaffold"},
    "fedbn": {"type": "sync", "description": "FedBN keeps local batch normalization parameters"},
    "fedbuff": {"type": "async_buffered", "buffer_size": 4, "description": "FedBuff scaffold"},
}

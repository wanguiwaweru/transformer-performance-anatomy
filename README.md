# Transformer Performance Anatomy

## Motivation

Modern large language models are increasingly constrained by systems-level bottlenecks such as attention computation, memory bandwidth, and batching strategies. Understanding these bottlenecks is essential for building efficient training and inference systems.

## Research Question

How do sequence length, batch size, and attention implementation affect transformer inference performance?

## Planned Experiments

- Sequence Length Scaling
- Batch Size Scaling
- KV Cache Performance
- Attention Profiling
- Memory Analysis

## Metrics

- Latency
- Throughput (tokens/sec)
- Peak GPU Memory
- CPU Utilization
- GPU Utilization

## Models

- GPT-2 (initial)
- Gemma (extension)
- Qwen (extension)
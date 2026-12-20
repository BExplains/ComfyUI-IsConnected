# BExplains IsConnected

**Version 1.0.0**

A small, dependency-free ComfyUI custom node that checks whether an optional input has a value. Its output is a `BOOLEAN` named `connected`.

Video introductions and tutorials: [Bjørn Furuknap on YouTube](https://youtube.com/@furuknap).

## Installation

From your ComfyUI directory:

```bash
cd custom_nodes
git clone https://github.com/BExplains/ComfyUI-IsConnected.git
```

Restart ComfyUI. The node appears as **BExplains IsConnected** under **BExplains / Logic**. No extra Python packages are required.

## Usage

Connect any output to the optional `value` input. The node returns `True` when the received value is not `None`, and `False` when the socket is disconnected or its upstream node supplies `None`.

`False`, `0`, empty text, and empty containers count as present values, so they return `True`.

The check runs after ComfyUI evaluates connected upstream nodes. It does not inspect the graph connection itself and cannot prevent those upstream nodes from executing. Use a lazy switch or another lazy node downstream if you need to skip a branch with missing input.

## Compatibility

The node has no third-party dependencies. It uses ComfyUI's Python custom-node interface and an any-type optional socket. The internal node ID is `BExplainsIsConnected`.

## Reporting problems

Open an [issue](https://github.com/BExplains/ComfyUI-IsConnected/issues) with your ComfyUI version, a minimal workflow, and the observed result.

## License

[MIT](LICENSE) © 2026 Bjørn Furuknap.

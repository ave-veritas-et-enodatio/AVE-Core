"""Shared pieces of the step on unlike ports (test note of 2026-12-27, question 310): the four-port net and spin matrices.
Lengths in contacts, d = 1; energies in the strength u of one plain step unless said otherwise. Nothing is stepped in time."""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S0 = np.eye(2, dtype=complex)
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
D = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)      # the four contacts, from a voxel A to a voxel B
SD = np.einsum('jc,cab->jab', D, S)                                               # spin along each contact
VOXEL = 8 / (3 * np.sqrt(3))                                                       # volume of one voxel, in contacts cubed


def screw(angle, axis=SD):
    """exp(i angle s) for spins s along the contacts."""
    return np.cos(angle) * S0 + 1j * np.sin(angle) * axis


def lattice(n, shift=0.5):
    """n^3 wave numbers of the four-port net's zone, evenly spread, and none on a point of high likeness if shift is not nought."""
    a = np.array([D[1] - D[0], D[2] - D[0], D[3] - D[0]])
    b = 2 * np.pi * np.linalg.inv(a).T
    f = (np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing='ij'), -1).reshape(-1, 3) + shift) / n
    return f @ b


def save(name, data):
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    with open(os.path.join(HERE, 'out', name + '.json'), 'w') as f:
        json.dump(data, f, indent=1, default=float)
    print(json.dumps(data, indent=1, default=float))

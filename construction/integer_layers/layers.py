"""Embed integer product schemes in layers that can have different widths."""

import numpy as np


def dual_maps(size, width, choice):
    """The last layer may select coordinates or use two explicit dual maps."""
    count, remainder = divmod(size, width)
    eye = np.eye(width, dtype=np.int64)
    slots = [(eye, eye)] * count
    if remainder:
        if len(choice) == remainder and isinstance(choice[0], int):
            p = q = eye[choice]
        else:
            p, q = (np.asarray(a, dtype=np.int64) for a in choice)
        if p.shape != (remainder, width) or q.shape != p.shape:
            raise ValueError("invalid layer dimensions")
        if not np.array_equal(p @ q.T, np.eye(remainder, dtype=np.int64)):
            raise ValueError("the two maps must be dual")
        slots.append((p, q))
    return slots


def move(factors, swaps):
    """Swap corresponding coordinates in both incident factors."""
    result = list(factors)
    for i, x, y in swaps:
        order = list(range(result[i].shape[1]))
        order[x], order[y] = order[y], order[x]
        result[i] = result[i][:, order, :]
        result[i - 1] = result[i - 1][:, :, order]
    return result


def prune(factors):
    keep = np.logical_and.reduce([side.any((1, 2)) for side in factors])
    return [side[keep] for side in factors]


def layers(n, shape, outer, plan, lookup):
    slots = [dual_maps(x, d, v) for x, d, v in zip(n, shape, plan["maps"], strict=True)]
    parts = []
    for t, term in enumerate(zip(*outer, strict=True)):
        # A contracted index can occur only if both incident factors survive.
        live = [
            [h for h, (p, q) in enumerate(axis)
             if (term[i - 1] @ p.T).any() and (q @ term[i]).any()]
            for i, axis in enumerate(slots)
        ]
        if not all(live):
            continue
        inner = lookup([len(axis) for axis in live])
        if swaps := plan.get("swap", {}).get(str(t)):
            inner = move(inner, swaps)

        triple = []
        for i in range(3):
            j = (i + 1) % 3
            f = np.zeros((len(inner[i]), n[i], n[j]), dtype=np.int64)
            for u, h in enumerate(live[i]):
                for v, k in enumerate(live[j]):
                    block = slots[i][h][1] @ term[i] @ slots[j][k][0].T
                    x, y = h * shape[i], k * shape[j]
                    f[:, x:x + block.shape[0], y:y + block.shape[1]] = (
                        inner[i][:, u, v, None, None] * block
                    )
            triple.append(f)
        parts.append(triple)
    return prune([np.concatenate(group) for group in zip(*parts)])

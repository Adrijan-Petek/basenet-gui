from basenet.generator import generate_erdos_renyi


def test_reproducible():
    a = generate_erdos_renyi(n=15, p=0.2, directed=False, weighted=True, seed=123).to_dict()
    b = generate_erdos_renyi(n=15, p=0.2, directed=False, weighted=True, seed=123).to_dict()
    assert a == b


def test_bounds():
    net = generate_erdos_renyi(n=5, p=0.0, directed=False, weighted=False, seed=1)
    assert len(net.edges) == 0

    net2 = generate_erdos_renyi(n=5, p=1.0, directed=False, weighted=False, seed=1)
    assert len(net2.edges) == 10  # 5 choose 2

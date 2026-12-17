from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    for ma_don in ["DG01", "DG02", "DG03"]:
        q.enqueue(ma_don)

    ket_qua = q.roi_hang("DG03")

    assert ket_qua is True
    assert q.to_list() == ["DG01", "DG02"]
    assert q.head is not None and q.head.value == "DG01"
    assert q.tail is not None and q.tail.value == "DG02"
    assert q.size() == 2


def test_roi_don_giat_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    for ma_don in ["DG01", "DG02", "DG03"]:
        q.enqueue(ma_don)

    ket_qua = q.roi_hang("DG01")

    assert ket_qua is True
    assert q.to_list() == ["DG02", "DG03"]
    assert q.head is not None and q.head.value == "DG02"
    assert q.tail is not None and q.tail.value == "DG03"
    assert q.size() == 2


def test_roi_don_giat_khong_ton_tai():
    q = LinkedQueue()
    for ma_don in ["DG01", "DG02"]:
        q.enqueue(ma_don)

    ket_qua = q.roi_hang("DG99")

    assert ket_qua is False
    assert q.to_list() == ["DG01", "DG02"]
    assert q.size() == 2


def test_roi_don_giat_khi_chi_co_mot_phan_tu():
    q = LinkedQueue()
    q.enqueue("DG01")

    ket_qua = q.roi_hang("DG01")

    assert ket_qua is True
    assert q.is_empty() is True
    assert q.to_list() == []
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0

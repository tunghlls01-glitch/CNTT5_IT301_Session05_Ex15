"""Danh sách đơn của tài xế giao ghép GrabFood, lưu bằng mảng động tự cài."""


class OrderArray:
    # Mảng động tự cài (Lesson 04) lưu mã đơn GrabFood của một tài xế giao ghép.
    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.moves = 0

    def __len__(self):
        return self._size

    def items(self):
        return [self._data[j] for j in range(self._size)]

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for j in range(self._size):
            new_data[j] = self._data[j]
        self._data = new_data
        self._capacity = new_capacity

    def append(self, value):
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self._data[self._size] = value
        self._size += 1

    def pop(self, index):
        value = self._data[index]
        for j in range(index, self._size - 1):
            self._data[j] = self._data[j + 1]
            self.moves += 1
        self._size -= 1
        self._data[self._size] = None
        return value

    # Các phương thức xử lý lô đơn.

    def extend(self, values):
        for don in values:
            self.append(don)

    def index_of(self, value):
        for vi_tri in range(self._size):
            if self._data[vi_tri] == value:
                return vi_tri
        raise ValueError(f"Không tìm thấy mã đơn {value}.")

    def remove_all(self, value):
        so_don_da_xoa = 0
        vi_tri = 0

        while vi_tri < self._size:
            if self._data[vi_tri] == value:
                self.pop(vi_tri)
                so_don_da_xoa += 1
                # Đơn kế tiếp vừa dời vào vị trí này.
            else:
                vi_tri += 1

        return so_don_da_xoa

    def remove_all_fast(self, value):
        so_don_ban_dau = self._size
        vi_tri_ghi = 0

        for vi_tri_doc in range(so_don_ban_dau):
            don = self._data[vi_tri_doc]
            if don != value:
                self._data[vi_tri_ghi] = don
                vi_tri_ghi += 1

        # Xóa dấu vết còn lại trong các ô từng chứa đơn.
        for vi_tri in range(vi_tri_ghi, so_don_ban_dau):
            self._data[vi_tri] = None

        self._size = vi_tri_ghi
        return so_don_ban_dau - vi_tri_ghi


if __name__ == "__main__":
    bag = OrderArray()
    bag.extend(["GF01", "GF02"])
    bag.append("GF03")
    print("Đơn đang giao:", bag.items())
    print("Vị trí GF02:", bag.index_of("GF02"))
    bag.append("GF02")
    print("Xóa GF02:", bag.remove_all("GF02"), "| còn:", bag.items())

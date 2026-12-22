"""Đối soát giỏ hàng giữa ứng dụng và trang web Lazada."""


def _insertion_sort(items):
    """Sắp xếp chèn tại chỗ; O(n) tốt nhất, O(n^2) xấu nhất, O(1) bộ nhớ phụ."""
    comparisons = 0

    for i in range(1, len(items)):
        current_item = items[i]
        j = i - 1

        # Đưa current_item về đúng vị trí trong phần bên trái đã có thứ tự.
        while j >= 0:
            comparisons += 1
            if items[j] > current_item:
                items[j + 1] = items[j]
                j -= 1
            else:
                break

        items[j + 1] = current_item

    return comparisons


def _selection_sort(items):
    """Sắp xếp chọn tại chỗ; O(n^2) ở cả tốt nhất/xấu nhất, O(1) bộ nhớ phụ."""
    comparisons = 0
    n = len(items)

    for i in range(n - 1):
        min_index = i

        # Tìm vị trí món nhỏ nhất trong đoạn chưa được sắp xếp.
        for j in range(i + 1, n):
            comparisons += 1
            if items[j] < items[min_index]:
                min_index = j

        # Chỉ đổi chỗ khi tìm được món nhỏ hơn vị trí hiện tại.
        if min_index != i:
            items[i], items[min_index] = items[min_index], items[i]

    return comparisons


def _same_items_v1_with_count(cart_a, cart_b):
    """Dùng insertion sort trên hai bản sao; O(n) tốt nhất, O(n^2) xấu nhất, O(n) bộ nhớ."""
    if len(cart_a) != len(cart_b):
        return False, 0

    copy_a = cart_a[:]
    copy_b = cart_b[:]

    comparisons = _insertion_sort(copy_a)
    comparisons += _insertion_sort(copy_b)

    # Hai bản sao đã có thứ tự: so sánh từng vị trí để kiểm tra cả số lần xuất hiện.
    for i in range(len(copy_a)):
        comparisons += 1
        if copy_a[i] != copy_b[i]:
            return False, comparisons

    return True, comparisons


def _same_items_v2_with_count(cart_a, cart_b):
    """Dùng selection sort trên hai bản sao; O(n^2) tốt/xấu nhất, O(n) bộ nhớ."""
    if len(cart_a) != len(cart_b):
        return False, 0

    copy_a = cart_a[:]
    copy_b = cart_b[:]

    comparisons = _selection_sort(copy_a)
    comparisons += _selection_sort(copy_b)

    # So sánh theo vị trí sau khi sắp xếp, nên không bỏ sót số lần lặp.
    for i in range(len(copy_a)):
        comparisons += 1
        if copy_a[i] != copy_b[i]:
            return False, comparisons

    return True, comparisons


def same_items_v1(cart_a, cart_b):
    """Insertion sort hai bản sao rồi so sánh; O(n) tốt nhất, O(n^2) xấu nhất, O(n) bộ nhớ."""
    is_same, _ = _same_items_v1_with_count(cart_a, cart_b)
    return is_same


def same_items_v2(cart_a, cart_b):
    """Selection sort hai bản sao rồi so sánh; O(n^2) mọi trường hợp, O(n) bộ nhớ."""
    is_same, _ = _same_items_v2_with_count(cart_a, cart_b)
    return is_same


def compare_carts(cart_a, cart_b):
    """Kiểm tra độ dài rồi dùng insertion sort; O(n) tốt nhất, O(n^2) xấu nhất, O(n) bộ nhớ."""
    if len(cart_a) != len(cart_b):
        return "Lệch số món: ứng dụng %d, web %d" % (len(cart_a), len(cart_b))

    if same_items_v1(cart_a, cart_b):
        return "Khớp %d món" % len(cart_a)

    return "Lệch món: cần đồng bộ lại"


if __name__ == "__main__":
    app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]
    web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]
    print(compare_carts(app, web), same_items_v1(app, web), same_items_v2(app, web))
    print(compare_carts(["SKU101", "SKU101", "SKU203"], ["SKU101", "SKU203", "SKU203"]))
    print(compare_carts(app, web[:4]))
    print(compare_carts([], []))
    print("Giỏ ứng dụng:", app)

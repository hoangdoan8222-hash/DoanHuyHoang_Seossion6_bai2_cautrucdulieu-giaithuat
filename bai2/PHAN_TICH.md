# PHAN TICH LOI NHAT KY GRABBIKE

## 1. Mo phong mang dong

Voi capacity ban dau bang 1, khi append 10 phan tu:

| Lan append | Size truoc append | Capacity cu | Capacity moi | So tham chieu chep |
|---|---:|---:|---:|---:|
| 2 | 1 | 1 | 2 | 1 |
| 3 | 2 | 2 | 4 | 2 |
| 5 | 4 | 4 | 8 | 4 |
| 9 | 8 | 8 | 16 | 8 |
| Tong | | | | 15 |

Dong `copies += 1` sai vi chi dem so lan mo rong, khong dem so tham chieu da chep. Sua thanh `copies += size`.

Voi n = 2^k, k >= 0, capacity ban dau bang 1, tong so tham chieu chep la 1 + 2 + ... + 2^(k-1) = 2^k - 1 = n - 1 (n = 1 thi tong bang 0). Cong them n lan ghi phan tu moi, tong chi phi la 2n - 1, thuoc O(n). Chi phi trung binh tren moi lan append la (2n - 1)/n < 2, nen append co do phuc tap O(1) khau hao. Mot lan append phai mo rong van co the ton O(n). Day la mo hinh gap doi, khong phai chinh sach cap phat chinh xac cua CPython.

## 2. Loi gom nhat ky

O lan them thu i, `log = log + [event]` tao list moi, chep i - 1 tham chieu cu va ghi 1 tham chieu moi. Tong so tham chieu cu duoc chep la n(n-1)/2. Voi 100000 su kien, tong la 4999950000. Neu tinh ca tham chieu moi trong list ket qua, tong la 5000050000. Do phuc tap O(n^2).

Sua bang `log.append(event)` de tong thoi gian la O(n), giu nguyen thu tu va tao list moi.

## 3. Do thoi gian

Do thuc te trong moi truong chay Python cua ChatGPT, dung timeit.repeat, moi lan do chay ham mot lan, lap 5 lan va lay trung vi. Du lieu duoc tao truoc khi bat dau do.

| So su kien | Thoi gian ma cu (giay) | He so tang |
|---:|---:|---:|
| 5000 | 0.019487 | - |
| 10000 | 0.076015 | 3.90 |
| 20000 | 0.327921 | 4.31 |

Khi n gap doi, thoi gian tang xap xi 4 lan, phu hop O(n^2). Ma moi xu ly 100000 su kien trong khoang 0.001347 giay, nho hon 1 giay trong moi truong do. Ket qua co the khac tren may khac.

## 4. Loi tinh dung luong

`sys.getsizeof(log)` chi do doi tuong list, bao gom vung luu tham chieu da cap phat va chi phi quan ly list. Noi dung chuoi khong nam truc tiep trong list. Vi vay list chua mot chuoi 1000 ky tu van co kich thuoc list nho.

Sua bang `sys.getsizeof(log) + sum(sys.getsizeof(record) for record in log)`. Cach nay phu hop voi cac ban ghi dang chuoi trong de bai; khong do de quy doi tuong long nhau hay loai trung doi tuong dung chung.

## 5. Du lieu kiem thu

### simulate_append

| Dau vao (n, capacity) | Ket qua mong doi |
|---|---|
| (1, 1) | (1, 0) |
| (10, 1) | (16, 15) |
| (1000, 1) | (1024, 1023) |

### log_bytes

| Dau vao | Ket qua mong doi |
|---|---|
| [] | sys.getsizeof([]) |
| ['GB2000'] | Kich thuoc list + kich thuoc chuoi GB2000 |
| ['x' * 1000] | Kich thuoc list + kich thuoc chuoi 1000 ky tu, lon hon 400 byte |

Gia tri byte cu the phu thuoc phien ban Python va nen tang.

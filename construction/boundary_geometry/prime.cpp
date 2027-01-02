// Read the nine slices of the 80 columns U_i tensor W_i reduced modulo 5.
// Enumerate projective points in a fixed chart and share the echelon
// form of equations already processed by every descendant in the chart.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

constexpr int n = 80, d = 9, p = 5;
using Row = array<uint8_t, n>;
using Matrix = vector<Row>;
Matrix H[d], eq[d][p];
Row basis[n];
bool used[n] = {};
vector<int> pivots;
int countByLoss[n + 1] = {}, current[d] = {}, first;
int inv[p] = {0, 1, 3, 2, 4};

void add(Row row) {
    for (int j = 0; j < n; ++j) {
        int x = row[j];
        if (!x)
            continue;
        if (!used[j]) {
            for (int k = j; k < n; ++k)
                basis[j][k] = row[k] * inv[x] % p;
            used[j] = true;
            pivots.push_back(j);
            return;
        }
        for (int k = j + 1; k < n; ++k)
            row[k] = (row[k] + (p - x) * basis[j][k]) % p;
    }
}

void back(size_t mark) {
    while (pivots.size() > mark) {
        used[pivots.back()] = false;
        pivots.pop_back();
    }
}

void walk(int j) {
    if (j == d) {
        int loss = n - int(pivots.size());
        countByLoss[loss]++;
        if (loss >= 5) {
            cout << loss << " ";
            for (int c : current)
                cout << c;
            cout << '\n';
        }
        return;
    }
    if (j == first) {
        walk(j + 1);
        return;
    }
    auto mark = pivots.size();
    for (int c = 0; c < (j < first ? 1 : p); ++c) {
        current[j] = c;
        for (const auto &row : eq[j][c])
            add(row);
        walk(j + 1);
        back(mark);
    }
}

int main(int argc, char **argv) {
    int rows;
    if (!(cin >> rows) || (rows != 36 && rows != 48))
        return 2;
    for (auto &m : H) {
        m.resize(rows);
        for (auto &row : m)
            for (auto &x : row) {
                int k;
                if (!(cin >> k) || k < 0 || k >= p)
                    return 2;
                x = k;
            }
    }
    if (argc == 2 && string(argv[1]) == "cuts") {
        // Each query specifies an exact basis for the retained functionals.
        int dim;
        while (cin >> dim) {
            if (dim < 0 || dim > 9)
                return 2;
            for (int j = 0; j < dim; ++j) {
                array<int, d> c{};
                for (auto &x : c)
                    if (!(cin >> x) || x < 0 || x >= p)
                        return 2;
                for (int i = 0; i < rows; ++i) {
                    Row r{};
                    for (int t = 0; t < d; ++t)
                        if (c[t]) {
                            for (int k = 0; k < n; ++k)
                                r[k] += c[t] * H[t][i][k];
                        }
                    for (auto &x : r)
                        x %= p;
                    add(r);
                }
            }
            cout << pivots.size() << '\n';
            back(0);
        }
        return 0;
    }
    for (first = 0; first < d; ++first) {
        for (int j = 0; j < d; ++j)
            if (j != first)
                for (int c = 0; c < p; ++c) {
                    for (int i = 0; i < rows; ++i) {
                        Row r{};
                        for (int k = 0; k < n; ++k)
                            r[k] = (H[j][i][k] + (p - c) * H[first][i][k]) % p;
                        add(r);
                    }
                    auto &m = eq[j][c];
                    m.clear();
                    for (auto k : pivots)
                        m.push_back(basis[k]);
                    back(0);
                }
        current[first] = 1;
        walk(0);
    }
    int total = 0;
    cout << "dist";
    for (int i = 0; i <= n; ++i)
        if (countByLoss[i]) {
            cout << " " << i << "=" << countByLoss[i];
            total += countByLoss[i];
        }
    cout << '\n';
    return total == 488281 ? 0 : 1;
}

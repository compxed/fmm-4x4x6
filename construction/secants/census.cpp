#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;

constexpr int n = SIZE, d = DIM, p = PRIME;
using Row = array<uint8_t, n>;
using Matrix = vector<Row>;
Matrix H[d], eq[d][p];
Row basis[n];
bool used[n] = {};
vector<int> pivots;
int countByLoss[n + 1] = {}, current[d] = {}, first;
int inv[p] = {};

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
    if (loss > BASE) {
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
  for (int i = 1; i < p; ++i)
    for (int j = 1; j < p; ++j)
      if (i * j % p == 1)
        inv[i] = j;
  int rows;
  if (!(cin >> rows) || (rows < 1 || rows > 4096))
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
  return (p - 1) * total + 1 ==
                 []() {
                   int v = 1;
                   for (int i = 0; i < d; i++)
                     v *= p;
                   return v;
                 }()
             ? 0
             : 1;
}

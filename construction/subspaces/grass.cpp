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
Matrix H[d];
Row basis[n];
bool used[n] = {};
vector<int> pivots;
int countByLoss[n + 1] = {};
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

using V = array<int, d>;
#include <map>
map<V, Matrix> pre;
int mask, s, rows;
int tot;
V a[d];
void space(int t);
void entries(int t, int pivot, int j) {
  if (j == d) {
    auto mark = pivots.size();
    auto v = a[t];
    if (!pre.count(v)) {
      vector<pair<int, Row>> saves;
      for (int k : pivots) {
        saves.push_back({k, basis[k]});
        used[k] = false;
      }
      pivots.clear();
      for (int i = 0; i < rows; i++) {
        Row u{};
        for (int l = 0; l < d; l++)
          if (v[l])
            for (int j = 0; j < n; j++)
              u[j] = (u[j] + v[l] * H[l][i][j]) % p;
        add(u);
      }
      Matrix buf;
      for (auto k : pivots)
        buf.push_back(basis[k]);
      pre[v] = move(buf);
      back(0);
      for (auto &kv : saves) {
        basis[kv.first] = kv.second;
        used[kv.first] = true;
        pivots.push_back(kv.first);
      }
    }
    for (auto &row : pre[v])
      add(row);
    space(t + 1);
    back(mark);
    return;
  }
  if (j <= pivot || ((mask >> j) & 1)) {
    a[t][j] = (j == pivot);
    entries(t, pivot, j + 1);
    return;
  }
  for (int x = 0; x < p; x++) {
    a[t][j] = x;
    entries(t, pivot, j + 1);
  }
}
void space(int t) {
  if (t == s) {
    int loss = n - int(pivots.size());
    tot++;
    countByLoss[loss]++;
    if (loss >= BASE && countByLoss[loss] <= 100) {
      cout << loss;
      for (int i = 0; i < s; i++) {
        cout << " ";
        for (int j : a[i])
          cout << j;
      }
      cout << '\n';
    }
    return;
  }
  int k = mask;
  for (int z = 0; z < t; z++)
    k = k & (k - 1);
  entries(t, __builtin_ctz(k), 0);
}
int main(int argc, char **argv) {
  for (int i = 1; i < p; i++)
    for (int j = 1; j < p; j++)
      if (i * j % p == 1)
        inv[i] = j;
  cin >> rows;
  for (auto &m : H) {
    m.resize(rows);
    for (auto &row : m)
      for (auto &x : row) {
        int v;
        cin >> v;
        x = v;
      }
  }
  for (s = 1; s < d; s++) {
    fill(countByLoss, countByLoss + n + 1, 0);
    tot = 0;
    for (mask = 1; mask < (1 << d); mask++)
      if (__builtin_popcount(mask) == s)
        space(0);
    cout << "dist " << s << " " << tot;
    for (int i = 0; i <= n; i++)
      if (countByLoss[i])
        cout << " " << i << "=" << countByLoss[i];
    cout << endl;
  }
}

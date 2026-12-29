// Enumerate the positive row and column lengths for a fixed set of groups.
// grouped_counts.py supplies one size and four support masks per group.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>

constexpr int N = 32;
struct Group {
    int size, output_rows, input_rows, output_cols, input_cols;
};
struct Split {
    std::array<int, 4> lengths;
    int total;
    std::array<int, 75> extent;
};
using Table = int[N+1][N+1];

int width(const std::array<int, 4>& lengths, int mask) {
    int result = 0;
    for (int i = 0; i < 4; ++i)
        if (mask & (1 << i)) result = std::max(result, lengths[i]);
    return result;
}

std::vector<Split> splits(bool rows, const std::vector<Group>& groups) {
    std::vector<Split> list;
    for (int a = 1; a < N; ++a)
    for (int b = 1; a+b < N; ++b)
    for (int c = 1; a+b+c <= N; ++c)
    for (int d = rows ? 0 : 1; d <= (rows ? 0 : N-a-b-c); ++d) {
        Split s{{a,b,c,d}, a+b+c+d, {}};
        int j = 0;
        for (auto g : groups) {
            int output = width(s.lengths, rows ? g.output_rows : g.output_cols);
            int input = width(s.lengths, rows ? g.input_rows : g.input_cols);
            s.extent[j++] = std::min(output, input);
        }
        list.push_back(s);
    }
    return list;
}

int main() {
    int n;
    if (!(std::cin >> n) || n < 1 || n > 75) return 1;
    std::vector<Group> groups(n);
    for (auto& g : groups) {
        if (!(std::cin >> g.size >> g.output_rows >> g.input_rows
                       >> g.output_cols >> g.input_cols)) return 1;
        if (g.size < 1 || g.size > 3) return 1;
        for (int bits : {g.output_rows, g.input_rows}) if (bits < 1 || bits > 7) return 1;
        for (int bits : {g.output_cols, g.input_cols}) if (bits < 1 || bits > 15) return 1;
    }
    // Table 0 contains reference costs for the outer dimension 8.
    // Tables 1 through 3 are the costs of the local inner products.
    Table cost[4]{};
    for (auto& table : cost)
    for (int i = 1; i <= N; ++i)
    for (int j = 1; j <= N; ++j) {
        int x;
        if (!(std::cin >> x) || x < 1 || x > N*N*N) return 1;
        table[i][j] = x;
    }
    auto rows = splits(true, groups), cols = splits(false, groups);
    if (rows.size() != 4960 || cols.size() != 35960) return 1;
    int lookup[75][N+1]{};
    for (const auto& p : rows) {
        for (int i = 0; i < n; ++i)
        for (int j = 1; j <= N; ++j)
            lookup[i][j] = cost[groups[i].size][p.extent[i]][j];
        for (const auto& q : cols) {
            int products = 0;
            for (int i = 0; i < n; ++i) products += lookup[i][q.extent[i]];
            if (products >= cost[0][p.total][q.total]) continue;
            cost[0][p.total][q.total] = cost[0][q.total][p.total] = products;
            std::cout << products;
            for (int i = 0; i < 3; ++i) std::cout << " " << p.lengths[i];
            for (int j : q.lengths) std::cout << " " << j;
            std::cout << "\n";
        }
    }
}

#include <bits/stdc++.h>
#include <string>

using namespace std;

void dbg_out() { cerr << endl; }
template<typename Head, typename... Tail>
void dbg_out(Head H, Tail... T) { cerr << ' ' << H; dbg_out(T... ); }
#define dbg(...) cerr << "(" << #__VA_ARGS__<< "):", dbg_out(__VA_ARGS__)

using ll = long long;

template<typename S, typename T> void smax(S &a, const T &b) { if (a < b) a = b; }
template<typename S, typename T> void smin(S &a, const T &b) { if (a > b) a = b; }

#define rng_init mt19937 rng(chrono::steady_clock::now().time_since_epoch().count())
#define rng_seed(x) mt19937 rng(x)
#define all(x) (x).begin(), (x).end()
#define sz(x) (int) (x).size()
// #define int long long

const int MXN = 1e5 + 5, INF = 1e9 + 5;

void solve() {
    int n, k;
    string s;
    cin >> n >> k >> s;

    int count_0 = count(s.begin(), s.end(), '0');
    int count_1 = count(s.begin(), s.end(), '1');
    int count_2 = count(s.begin(), s.end(), '2');
    
    string result(n, '+');

    for (int i = 0; i < n; ++i) {
        if (i < count_0 + count_2 || i>= n - count_1 - count_2) result[i] = '?';
        if (i < count_0 || i >= n - count_1 || k==n) result[i] = '-';
    }

    cout<<result<<"\n";
}

signed main() {
    ios_base :: sync_with_stdio(false);
    cin.tie(nullptr);

    int TC;
    cin >> TC;
    while (TC -- ) solve();
}
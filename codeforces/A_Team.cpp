#include <bits/stdc++.h>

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

int solve() {
    int p, q, r, count=0;
    cin >> p >> q >> r;
    p+q+r >= 2 ? count=1 : count=0;
    return count;
}

signed main() {
    ios_base :: sync_with_stdio(false);
    cin.tie(nullptr);

    int TC, count=0;
    cin >> TC;
    while (TC -- ) count+=solve();
    cout<<count;;
}
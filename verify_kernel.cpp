// Read one sparse tensor encoded by verify.py, after denominators are cleared.
// All arithmetic below is unsigned, in Z/(2^bits). The driver's bound
// on every residual is strictly less than 2^bits.
#include <cstdint>
#include <vector>
#include <iostream>
#include <algorithm>
#include <utility>
#include <stdexcept>
using namespace std;
using u64=uint64_t;
using wide=unsigned __int128;
template<class T> void readval(T& x) {
    if (!cin.read(reinterpret_cast<char*>(&x), sizeof(x))) throw runtime_error("truncated input");
}
template<class T> struct Entry {uint32_t i; T c;};
template<class T>
int verify(uint32_t m, uint32_t k, uint32_t n, uint32_t r) {
    uint32_t a=m*k,b=k*n,c=m*n;
    vector<vector<Entry<T>>> slices(a),v(r),w(r);
    T unit;
    readval(unit);
    for(uint32_t t=0;t<r;t++) for(uint32_t f=0;f<3;f++) {
        uint32_t len; readval(len);
        uint32_t size=f==0?a:(f==1?b:c);
        if (!len || len>size) throw runtime_error("row length");
        for(uint32_t j=0;j<len;j++){
            uint32_t i; readval(i);
            T coeff; readval(coeff);
            if(i>=size) throw runtime_error("coordinate out of range");
            if(f==0) slices[i].push_back({t,coeff});
            else (f==1?v[t]:w[t]).push_back({i,coeff});
        }
    }
    if(cin.peek()!=EOF) throw runtime_error("extra input");
    vector<T> block(b*c);
    for(uint32_t h=0;h<a;h++){
        fill(block.begin(),block.end(),0);
        for(auto u:slices[h]){
            const auto &out=w[u.i];
            for(auto y:v[u.i]) {
                T coeff = u.c*y.c;
                T *row=block.data()+y.i*c;
                for(auto z:out)row[z.i]+=coeff*z.c;
            }
        }
        for(uint32_t ell=0;ell<n;ell++)block[((h%k)*n+ell)*c + ell*m+h/k]-=unit;
        for(uint32_t t=0;t<block.size();t++) if (block[t]!=0){
            cerr<<"Brent residual at "<<h<<" "<<t/c<<" "<<t%c<<"\n";
            return 1;
        }
    }
    return 0;
}
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    uint32_t m,k,n,r,bits;readval(m);readval(k);readval(n);readval(r);readval(bits);
    if(!m || !k || !n || m>112 || k>112 || n>112 || u64(m)*k*n*n>4000000 || !r || r>10000) return 2;
    if(bits==64)return verify<u64>(m,k,n,r);
    if(bits==128)return verify<wide>(m,k,n,r);
    return 2;
}

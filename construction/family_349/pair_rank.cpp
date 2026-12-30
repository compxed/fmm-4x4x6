// Rank of the matrix with columns A_i (tensor product) B_i over the prime field.
// Generate the coordinate rows and eliminate from shorter supports first.
#include <cstdint>
#include <vector>
#include <algorithm>
#include <iostream>
#include <stdexcept>
#include <numeric>
using namespace std;
using u=uint32_t;
using Entry=pair<u,u>;
using Vec=vector<Entry>;
constexpr u p=1000000007;
u mul(u a,u b){return uint64_t(a)*b%p;}
u inverse(u x){ u a=1; for(u k=p-2;k;k>>=1){ if(k&1)a=mul(a,x);x=mul(x,x); }return a;}
bool nullspace=false;
u rank2(const vector<Vec>& A,const vector<Vec>& B,int a,int b){
    int n=A.size();
    vector<Vec> rows(a*b),basis(n);
    for(int t=0;t<n;t++) for(auto [i,x]:A[t])for(auto [j,y]:B[t])
        rows[i*b+j].emplace_back(t,mul(x,y));
    vector<u> order;
    for(int i=0;i<a*b;i++) if(!rows[i].empty()) order.push_back(i);
    stable_sort(order.begin(),order.end(),[&](u i,u j){return rows[i].size()<rows[j].size();});
    // If a row has an as-yet unused variable and no used variables, it is easy.
    // Always use the first entry as pivot. Each stored vector is sorted.
    int rank=0;
    Vec w;
    for(auto k:order){
        Vec v=move(rows[k]);
        while(!v.empty()){
            auto [i,c]=v[0]; Vec &ref=basis[i];
            if(ref.empty()){
                u s=inverse(c);
                for(auto &e:v)e.second=mul(e.second,s);
                ref=move(v);
                if(++rank==n)return rank;
                break;
            }
            w.clear();
            size_t j=1,h=1;
            while(j<v.size() || h<ref.size()){
                if(h==ref.size() || (j<v.size() && v[j].first<ref[h].first)){
                    w.push_back(v[j++]);continue;
                }
                u idx=ref[h].first,z=mul(p-c,ref[h++].second);
                if(j<v.size() && v[j].first==idx){
                    z+=v[j++].second;
                    if(z>=p)z-=p;
                }
                if(z) w.emplace_back(idx,z);
            }
            v.swap(w);
        }
    }
    if(nullspace) for(int j=0;j<n;j++)if(basis[j].empty()){
        vector<u> x(n,0); x[j]=1;
        for(int i=n-1;i>=0;i--) if(!basis[i].empty()){
            u h=0;
            for(auto [b,v]:basis[i]){ h+=mul(v,x[b]); if(h>=p)h-=p; }
            x[i]=(h?p-h:0);
        }
        cout<<j;
        for(int i=0;i<n;i++)if(x[i])cout<<" "<<i<<" "<<x[i];
        cout<<endl;
    }
    return rank;
}
u get(){u x;if(!cin.read((char*)&x,4))throw runtime_error("truncated");return x;}
int main(int argc,char** argv){
    u r=get(),sizes[3]={get(),get(),get()};
    if(!r||r>20000)throw runtime_error("size");
    vector<Vec> T[3];
    for(int k=0;k<3;k++){
        if(sizes[k]>2000)throw runtime_error("size");
        T[k].resize(r);
        for(auto &row:T[k]){
            u n=get();if(!n||n>sizes[k])throw runtime_error("empty or long");
            for(u j=0;j<n;j++){
                u i=get(),c=get();if(i>=sizes[k]||c==0||c>=p)throw runtime_error("coefficient");
                row.emplace_back(i,c);
            }
        }
    }
    if(argc>1){
        int k=stoi(argv[1]); if(k<0||k>2)throw runtime_error("factor");
        nullspace=true;
        rank2(T[k],T[(k+1)%3],sizes[k],sizes[(k+1)%3]);return 0;
    }
    for(int k=0;k<3;k++) cout<<rank2(T[k],T[(k+1)%3],sizes[k],sizes[(k+1)%3])<<" "<<flush;
    cout<<endl;
}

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
    // Generate the rows of the pair matrix in increasing support order.
    // The t-th bit of a coordinate records whether column t uses it.
    using Bits = uint64_t;
    int words=(n+63)/64;
    vector<vector<Bits>> L(a,vector<Bits>(words)), R(b,vector<Bits>(words));
    vector<u> x(a*n), y(b*n);
    vector<int> perm(n);
    iota(perm.begin(),perm.end(),0);
    stable_sort(perm.begin(),perm.end(),[&](int i,int j){
        return A[i].size()*B[i].size()<A[j].size()*B[j].size();
    });
    for(int t=0;t<n;t++) {
        for(auto [i,z]:A[perm[t]]) {
            L[i][t/64] |= Bits(1)<<(t%64);
            x[i*n+t]=z;
        }
        for(auto [i,z]:B[perm[t]]) {
            R[i][t/64] |= Bits(1)<<(t%64);
            y[i*n+t]=z;
        }
    }
    vector<vector<u>> rows(n+1);
    for(int i=0;i<a;i++) for(int j=0;j<b;j++){
        int len=0;
        for(int w=0;w<words;w++) len+=__builtin_popcountll(L[i][w]&R[j][w]);
        if(len) rows[len].push_back(i*b+j);
    }
    // A unit pivot proves that the corresponding variable is zero in
    // every relation. It can be left out when generating further rows.
    vector<Bits> live(words,~Bits(0));
    vector<Vec> basis(n);
    vector<u> v(n);
    vector<Bits> active(words);
    int rank=0;
    vector<u> deferred;
    // First process rows hitting columns without pivots. A second pass
    // consumes all remaining rows unless the first already has full rank.
    for(int pass=0;pass<2;pass++){
        vector<Bits> freevars(words,~Bits(0));
        if(pass==1)rows={move(deferred)};
        for(const auto& group:rows) for(u k:group){
            u i=k/b,j=k%b;
            if(pass==0){
                bool fresh=false;
                for(int w=0;w<words;w++){
                    if(L[i][w]&R[j][w]&freevars[w]){fresh=true;break;}
                }
                if(!fresh){deferred.push_back(k);continue;}
            }
            int first=words,last=-1;
            for(int w=0;w<words;w++){
                Bits mask=L[i][w]&R[j][w]&live[w];
                if(!mask)continue;
                first=min(first,w);last=w;
                active[w]=mask;
                while(mask){
                    u t=64*w+__builtin_ctzll(mask);
                    v[t]=mul(x[i*n+t],y[j*n+t]);
                    mask&=mask-1;
                }
            }
            // Eliminate into a dense scratch row. Iterate over its nonzero
            // positions using a bit set, storing normalized pivots sparsely.
            for(int w=first;w<=last;w++){
                while(active[w]){
                    u t=w*64+__builtin_ctzll(active[w]);
                    auto &ref=basis[t];
                    if(ref.empty()){
                        u scale=inverse(v[t]);
                        for(int h=w;h<=last;h++){
                            while(active[h]){
                                u q=h*64+__builtin_ctzll(active[h]);
                                ref.emplace_back(q,mul(scale,v[q]));
                                v[q]=0;
                                active[h]&=active[h]-1;
                            }
                        }
                        freevars[w]&=~(Bits(1)<<(t%64));
                        if(ref.size()==1)live[w]&=~(Bits(1)<<(t%64));
                        if(++rank==n)return rank;
                        // If the whole tail of a pivot is known to vanish, the
                        // pivot is equivalent to a unit row. Work backwards.
                        if(rank%128==0){
                            for(int z=n-1;z>=0;z--){
                                auto& r=basis[z];
                                if(r.size()<2)continue;
                                bool fixed=true;
                                for(size_t h=1;h<r.size();h++){
                                    auto q=r[h].first;
                                    if((live[q/64]>>(q%64))&1){fixed=false;break;}
                                }
                                if(fixed){
                                    r.resize(1);
                                    live[z/64]&=~(Bits(1)<<(z%64));
                                }
                            }
                        }
                        break;
                    }
                    u factor=p-v[t];
                    for(auto [q,z]:ref){
                        u next=v[q]+mul(factor,z);
                        if(next>=p)next-=p;
                        if(bool(next)!=bool(v[q]))active[q/64]^=Bits(1)<<(q%64);
                        v[q]=next;
                    }
                    last=max(last,int(ref.back().first/64));
                }
            }
        }
    }
    // Optional single-pair mode reports a basis in original product order.
    if(nullspace) for(int j=0;j<n;j++)if(basis[j].empty()){
        vector<u> x(n,0); x[j]=1;
        for(int i=n-1;i>=0;i--) if(!basis[i].empty()){
            u h=0;
            for(auto [b,v]:basis[i]){ h+=mul(v,x[b]); if(h>=p)h-=p; }
            x[i]=(h?p-h:0);
        }
        cout<<perm[j];
        for(int i=0;i<n;i++)if(x[i])cout<<" "<<perm[i]<<" "<<x[i];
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

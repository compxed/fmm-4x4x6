// Independent verifier. Exact primitive factors and whole integer slices, without modular tests.
#include <bits/stdc++.h>
#include <gmpxx.h>
using namespace std;
void need(bool x,const char* why){if(!x)throw runtime_error(why);}
using I=__int128_t;
I small(const mpz_class& v){
 if(mpz_fits_slong_p(v.get_mpz_t()))return v.get_si();
 need(mpz_sizeinbase(v.get_mpz_t(),2)<128,"large integer");
 unsigned __int128 z=0; size_t n; mpz_export(&z,&n,1,16,0,0,v.get_mpz_t()); return v<0?-I(z):I(z);
}
struct Row{vector<pair<int,int>> items; vector<pair<int,mpz_class>> prim; mpq_class g=1; mpz_class peak=0;};
struct Coef{mpq_class val;long long freq=0;};
vector<Coef> coeff;
unordered_map<string_view,int> ids;
string raw; const char *p,*last;
void blanks(){while(p<last&&isspace(*p))++p;}
void take(char c){blanks();need(p<last && *p++==c,"syntax");}
void label(char c){take('"');take(c);take('"');take(':');}
int num(){blanks();int x=0;need(p<last && isdigit(*p),"missing natural");while(p<last&&isdigit(*p)){need(x<1000000,"size");x=x*10+(*p++-'0');}return x;}
int atom(){
 blanks();bool quote=p<last&&*p=='"';if(quote)p++;
 auto a=p;
 if(p<last&&*p=='-')++p;
 need(p<last&&isdigit(*p)&&*p!='0',"bad coefficient");
 do{++p;}while(p<last&&isdigit(*p));
 if(quote){need(p<last&&*p++=='/',"missing slash");need(p<last&&isdigit(*p)&&*p!='0',"zero denominator");while(p<last&&isdigit(*p))++p;}
 string_view key(a,p-a);
 if(quote)take('"');
 auto [it,newid]=ids.emplace(key,coeff.size());
 if(newid){mpq_class v(string(key),10);v.canonicalize();need(v!=0,"zero");coeff.push_back({v,0});}
 coeff[it->second].freq++;
 return it->second;
}
int s[3],r,L[3];
vector<Row> T[3];long long counts[3],ops;
mpz_class unit=1,bound=0;
vector<mpq_class> w;
void parse(){
 p=raw.data();last=p+raw.size();
 take('{');label('n');take('[');
 for(int i=0;i<3;i++){if(i)take(',');s[i]=num();need(s[i]>0&&s[i]<=112,"dimension");}
 take(']');take(',');label('m');r=num();need(r>0&&r<=30000,"rank");
 for(int h=0;h<3;h++){
  L[h]=s[h]*s[(h+1)%3];T[h].resize(r);
  take(',');label("uvw"[h]);take('[');
  for(int t=0;t<r;t++){
   if(t)take(',');
   take('[');Row& a=T[h][t];
   for(int i=0;i<L[h];i++){
    if(i){if(p<last&&*p==',')++p;else take(',');}
    if(p<last&&*p=='0'){p++;continue;}
    blanks();if(p<last&&*p=='0'){p++;continue;}
    a.items.emplace_back(i,atom());counts[h]++;
   }
   take(']');need(!a.items.empty(),"empty factor");
  }
  take(']');
 }
 take('}');blanks();need(p==last,"trailing data");
}
void primitive(){
 vector<int> tag(coeff.size(),-1);vector<mpz_class> norm(coeff.size());
 vector<int> used;
 for(int h=0;h<3;h++)for(int t=0;t<r;t++){
  Row& a=T[h][t];
  used.clear();mpz_class n=0,d=1;
  for(auto [i,id]:a.items)if(tag[id]!=h*r+t){
    tag[id]=h*r+t;used.push_back(id);
    auto& q=coeff[id].val;
    n=gcd(n,q.get_num());d=lcm(d,q.get_den());
  }
  a.g=mpq_class(n,d);a.g.canonicalize();
  for(auto id:used){
   mpq_class z=coeff[id].val/a.g;need(z.get_den()==1,"non-primitive");
   norm[id]=z.get_num();mpz_class y=abs(z.get_num());if(y>a.peak)a.peak=y;
  }
  a.prim.reserve(a.items.size());
  for(auto [i,id]:a.items)a.prim.emplace_back(i,norm[id]);
 }
 w.resize(r);
 for(int t=0;t<r;t++){w[t]=1;long long n=1;
  for(int h=0;h<3;h++){w[t]*=T[h][t].g;n*=T[h][t].items.size();}
  unit=lcm(unit,w[t].get_den());ops+=n;
 }
 bound=unit;
 for(int t=0;t<r;t++){
  w[t]*=unit;need(w[t].get_den()==1,"unit");
  bound+=w[t].get_num()*T[0][t].peak*T[1][t].peak*T[2][t].peak;
 }
}
template<class Z> long long audit(){
 using E=pair<int,Z>;
 int h=0;
 for(int i=1;i<3;i++)if(L[i]>L[h])h=i;
 int u=(h+1)%3,v=(h+2)%3;
 if(counts[u]>counts[v])swap(u,v);
 vector<vector<E>> a(L[h]),b(r),c(r);
 for(int t=0;t<r;t++){
  Z k=Z(small(w[t].get_num()));
  for(auto [i,x]:T[h][t].prim)a[i].emplace_back(t,Z(small(x))*k);
  for(auto [i,x]:T[u][t].prim)b[t].emplace_back(i,Z(small(x)));
  for(auto [i,x]:T[v][t].prim)c[t].emplace_back(i,Z(small(x)));
 }
 vector<Z> R(size_t(L[u])*L[v]);
 long long errors=0;
 for(int ix=0;ix<L[h];ix++){
  fill(R.begin(),R.end(),0);
  for(auto [t,x]:a[ix]){
   auto const &y=b[t]; auto const &z=c[t];
   for(auto [i,co]:y){
    Z val=x*co; Z* at=R.data()+i*L[v];
    for(auto [j,k]:z)at[j]+=val*k;
   }
  }
  int row[3];row[h]=ix/s[(h+1)%3];row[(h+1)%3]=ix%s[(h+1)%3];
  for(int i=0;i<s[(h+2)%3];i++){
   row[(h+2)%3]=i;
   int Iu=row[u]*s[(u+1)%3]+row[(u+1)%3],Iv=row[v]*s[(v+1)%3]+row[(v+1)%3];
   R[Iu*L[v]+Iv]-=Z(small(unit));
  }
  for(Z x:R)errors+=x!=0;
 }
 return errors;
}
// Multi-precision path for larger primitive factors and denominators.
// Traverse the largest mode by slices and use GMP fused exact multiply-add.
long long audit_big(){
 using E=pair<int,mpz_class>;
 int h=0;
 for(int i=1;i<3;i++)if(L[i]>L[h])h=i;
 int u=(h+1)%3,v=(h+2)%3;
 if(counts[u]>counts[v])swap(u,v);
 vector<vector<E>> a(L[h]);
 for(int t=0;t<r;t++)for(auto& [i,x]:T[h][t].prim)
    a[i].emplace_back(t,x*w[t].get_num());
 vector<mpz_class> R(size_t(L[u])*L[v]);
 long long errors=0;
 mpz_class coef;
 for(int ix=0;ix<L[h];ix++){
  for(auto& [t,x]:a[ix]){
   for(auto& [i,y]:T[u][t].prim){
    coef=x*y; auto at=R.data()+i*L[v];
    for(auto& [j,z]:T[v][t].prim)mpz_addmul(at[j].get_mpz_t(),coef.get_mpz_t(),z.get_mpz_t());
   }
  }
  int row[3];row[h]=ix/s[(h+1)%3];row[(h+1)%3]=ix%s[(h+1)%3];
  for(int i=0;i<s[(h+2)%3];i++){
   row[(h+2)%3]=i;
   int Iu=row[u]*s[(u+1)%3]+row[(u+1)%3],Iv=row[v]*s[(v+1)%3]+row[(v+1)%3];
   R[Iu*L[v]+Iv]-=unit;
  }
  for(auto& x:R)if(x!=0){errors++;x=0;}
 }
 return errors;
}
int main(int argc,char**argv){
 try{
  ios::sync_with_stdio(false);cin.tie(nullptr);
  need(argc==2,"pass byte count");auto length=stoull(argv[1]);need(length<=500000000,"size");raw.resize(length);cin.read(raw.data(),raw.size());need(cin&&cin.peek()==EOF,"length");parse();

  long long nz=0,non=0,frac=0;mpz_class den=1;mpq_class peak=0;
  for(auto &a:coeff){mpq_class q=abs(a.val);nz+=a.freq;if(q!=1)non+=a.freq;if(q.get_den()!=1)frac+=a.freq;
   den=lcm(den,q.get_den());if(q>peak)peak=q;}
  cout<<s[0]<<"x"<<s[1]<<"x"<<s[2]<<" "<<r<<" "<<den<<" "<<peak<<" "<<nz<<" "<<non<<" "<<frac<<" "<<coeff.size();
  {
   primitive();
   int bits=mpz_sizeinbase(bound.get_mpz_t(),2);

   auto errors=bits<31?audit<int32_t>():bits<63?audit<int64_t>():bits<128?audit<I>():audit_big();
   cout<<" "<<1LL*L[0]*L[1]*L[2]<<" "<<errors<<" "<<bits<<" "<<ops<<" "<<unit;
  }
  cout<<"\n";
 }catch(exception&x){cerr<<x.what()<<"\n";return 1;}
}

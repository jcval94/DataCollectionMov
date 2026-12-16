// BR17 fixed-margin null, deterministic seed. Input: n m seed draws burn thin mode,
// then season and decimal bitmask per row. Output one CSV row per draw.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <random>
#include <unordered_map>
#include <vector>
#include <stdexcept>
using U=uint64_t;
int pop(U x){return __builtin_popcountll(x);}
U choosebit(U x, std::mt19937_64 &g){
 int k=std::uniform_int_distribution<int>(0,pop(x)-1)(g);
 while(k--) x&=x-1;
 return x & (~x+1);
}
int main(){
 int n,m,draw,burn,thin,mode; U seed;
 if(!(std::cin>>n>>m>>seed>>draw>>burn>>thin>>mode) || m<1 || m>63 || n<2)return 2;
 std::vector<U> orig(n); std::array<std::vector<int>,32> groups;
 for(int i=0,s;i<n;i++){std::cin>>s>>orig[i];groups.at(s).push_back(i);}
 std::vector<int> seasons;
 for(int s=1;s<=31;s++)if(groups[s].size()>=2)seasons.push_back(s);
 if(seasons.empty())return 3;
 auto margins=[&](const std::vector<U>&x){
  std::vector<int> v(32*m);
  for(int s:seasons) for(int i:groups[s])for(int j=0;j<m;j++)v[s*m+j]+=(x[i]>>j)&1;
  return v;
 };
 auto baseline=margins(orig);
 auto x=orig; std::mt19937_64 g(seed);
 uint64_t accepted=0,attempted=0;
 auto swap=[&](){
  attempted++;
  auto &ids=groups[seasons[std::uniform_int_distribution<int>(0,seasons.size()-1)(g)]];
  int a=std::uniform_int_distribution<int>(0,ids.size()-1)(g);
  int b=std::uniform_int_distribution<int>(0,ids.size()-2)(g); if(b>=a)b++;
  int i=ids[a],j=ids[b]; U p=x[i]&~x[j],q=x[j]&~x[i];
  if(!p||!q)return;
  U flip=choosebit(p,g)|choosebit(q,g);
  x[i]^=flip;x[j]^=flip;accepted++;
 };
 auto measure=[&](){
  std::unordered_map<U,int> counts; counts.reserve(n*2);
  for(U v:x)counts[v]++;
  int covered=0;std::vector<int> edges(m,0);
  for(auto [v,c]:counts){
   bool has=false;
   for(int j=0;j<m;j++){
    U bit=U(1)<<j; auto it=counts.find(v^bit);
    if(it!=counts.end()){has=true;if(!(v&bit)) edges[j]+=c*it->second;}
   }
   if(has)covered+=c;
  }
  std::cout<<covered<<","<<attempted<<","<<accepted;
  for(int z:edges)std::cout<<","<<z;
  std::cout<<"\n";
 };
 if(mode==0)for(int i=0;i<burn;i++)swap();
 for(int d=0;d<draw;d++){
  if(mode==0){for(int i=0;i<thin;i++)swap();}
  else{
   // Independent permutations of each column within season, NOT row load.
   x=orig;
   for(int s:seasons)for(int j=0;j<m;j++){
    auto &ids=groups[s]; std::vector<int> ones;
    for(int i:ids)ones.push_back((orig[i]>>j)&1);
    std::shuffle(ones.begin(),ones.end(),g);
    U bit=U(1)<<j;for(size_t k=0;k<ids.size();k++) x[ids[k]]=(x[ids[k]]&~bit)|(ones[k]?bit:0);
   }
  }
  if(margins(x)!=baseline)throw std::runtime_error("column margins changed");
  if(mode==0)for(int i=0;i<n;i++)if(pop(x[i])!=pop(orig[i]))throw std::runtime_error("row margin changed");
  measure();
 }
}

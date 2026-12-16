// Fixed-margins null: symmetric 2x2 proposals within season, including self-loops.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
int main(int argc,char** argv) {
  if(argc!=3) return 2;
  std::mt19937 gen(std::stoul(argv[1])); int samples=std::stoi(argv[2]), n,d,g;
  if(!(std::cin>>n>>d>>g)) return 2;
  std::vector<int> starts{0}; int v;
  for(int i=0;i<g;i++){std::cin>>v;starts.push_back(starts.back()+v);}
  if(starts.back()!=n) return 2;
  std::vector<unsigned char>x(n*d); int ones=0;
  for(auto &z:x){std::cin>>v; if(v!=0&&v!=1)return 2; z=v; ones+=v;}
  std::uniform_int_distribution<int> group(0,g-1), col(0,d-1);
  long long accepted=0, attempts=0;
  auto move=[&](){
    ++attempts; int s=group(gen), a=starts[s], b=starts[s+1]-1;
    std::uniform_int_distribution<int> row(a,b);
    int r1=row(gen), r2=row(gen), c1=col(gen), c2=col(gen);
    if(r1==r2||c1==c2)return;
    auto &u=x[r1*d+c1],&v=x[r1*d+c2],&w=x[r2*d+c1],&z=x[r2*d+c2];
    if(u==z&&v==w&&u!=v){std::swap(u,v);std::swap(w,z);++accepted;}
  };
  for(int i=0;i<10*ones;i++)move();
  for(int s=0;s<samples;s++){for(int i=0;i<ones;i++)move();std::cout.write(reinterpret_cast<char*>(x.data()),x.size());}
  std::cerr<<"{\"attempts\":"<<attempts<<",\"accepted\":"<<accepted<<",\"burn_in\":"<<10*ones<<",\"thin\":"<<ones<<",\"acceptance\":"<<double(accepted)/attempts<<"}";
}

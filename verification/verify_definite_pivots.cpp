// Independent exhaustive check of the real intervals and finite residue classes.
// Build with a C++11 compiler. All interval comparisons use integer arithmetic.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <vector>

using Int = long long;
struct Pair { Int a,b; };
struct Poly { Int a,b,c; };
struct Move { int a,b; bool conjugate, skew; Poly other; };
const std::array<int,4> primes = {{3,5,11,19}};
const int panels = 8192;
std::vector<Move> moves;
std::array<std::vector<std::vector<int> >,4> weights;
std::array<Int,4> visited = {{0,0,0,0}};

int gcd_int(int a,int b) { return b ? gcd_int(b,a%b) : a; }
Int norm(Pair v) { return v.a*v.a + v.a*v.b - v.b*v.b; }
Pair multiply(const Move& m, Pair v) {
    if (m.conjugate) v = {v.a+v.b,-v.b};
    return {m.a*v.a + m.b*v.b, m.a*v.b + m.b*(v.a+v.b)};
}
Int other(const Move& m, Pair z) {
    const Int k=m.skew ? 3*z.a-z.b : z.a, l=-z.b;
    return m.skew ? k*k-k*l-l*l : k*k-5*k*l-5*l*l;
}
Int signed_value(const Move& m, Pair input) {
    return (norm({m.a,m.b})>0 ? -1 : 1)*other(m,multiply(m,input));
}
bool nonnegative(Poly f, Int i) {
    const Int j=i+1, N=panels;
    if ((f.a*i+f.b*N)*i+f.c*N*N<0 || (f.a*j+f.b*N)*j+f.c*N*N<0) return false;
    if (f.a<=0 || -f.b*N<=2*f.a*i || -f.b*N>=2*f.a*j) return true;
    return 4*f.a*f.c>=f.b*f.b;
}
void setup() {
    for (int a=-24;a<=24;++a) for (int b=0;b<=24;++b) {
        if (gcd_int(std::abs(a),b)!=1) continue;
        for (int f=0;f<2;++f) for (int j=0;j<2;++j) {
            Move m={a,b,bool(j),bool(f),{0,0,0}};
            const Int zero=signed_value(m,{1,0}), one=signed_value(m,{1,1}), minus=signed_value(m,{1,-1});
            m.other={(one+minus)/2-zero,(one-minus)/2,zero};
            moves.push_back(m);
        }
    }
    std::stable_sort(moves.begin(),moves.end(),[](const Move& a,const Move& b) {
        return std::abs(a.a)+a.b<std::abs(b.a)+b.b;
    });
    for (int j=0;j<4;++j) {
        const int p=primes[j];
        for (int i=0;i<=p;++i) {
            const Pair point = i==p ? Pair{1,0} : Pair{i,1};
            if (norm(point)%p==0) continue;
            std::vector<int> w;
            for (const Move& m:moves) {
                const Pair z=multiply(m,point);
                int factor=1;
                if (p==3 && m.skew) factor=z.b%3==0 ? 1 : 0;
                else if (p==3) factor=(z.a+z.b)%3==0 ? 0 : 1;
                else if (other(m,z)%p==0) factor=p;
                w.push_back(factor);
            }
            weights[j].push_back(w);
        }
    }
}
bool cover(int i,int depth,const std::vector<int>& previous) {
    for (const auto& local:weights[depth]) {
        ++visited[depth];
        bool covered=false;
        for (size_t j=0;j<moves.size();++j) {
            const Int d=previous[j]*local[j]*(moves[j].skew ? 9 : 1);
            if (!d) continue;
            const Poly f=moves[j].other;
            if (nonnegative(f,i) && nonnegative({-d-f.a,d-f.b,d-f.c},i)) {
                covered=true;
                break;
            }
        }
        if (covered) continue;
        if (depth==3) return false;
        std::vector<int> next(previous.size());
        for (size_t j=0;j<next.size();++j) next[j]=previous[j]*local[j];
        if (!cover(i,depth+1,next)) return false;
    }
    return true;
}
int main() {
    setup();
    const std::vector<int> start(moves.size(),1);
    for (int i=0;i<panels;++i) {
        if (!cover(i,0,start)) { std::cerr<<"uncovered panel "<<i<<"\n"; return 1; }
    }
    std::cout<<moves.size()<<" moves verified on "<<panels<<" closed intervals; residue branches checked";
    for (Int n:visited) std::cout<<" "<<n;
    std::cout<<"\n";
}

// Compile with an ordinary C++11 compiler. Run handshake 10000, for example.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>

using Integer = long long;

struct History {
    Integer first_left, first_right, remaining;
    Integer first() const { return first_left * first_right; }
    Integer second() const { return (first_left + first_right) * remaining; }
};

// Splitting a group of size s with handshake count p solves x(s-x)=p.
Integer split(Integer s, Integer p) {
    Integer d = s*s - 4*p;
    if (d < 0) return 0;
    // Bit j is set precisely when j is a square modulo 64.
    if (((0x0202021202030213ULL >> (d%64)) & 1)==0) return 0;
    Integer r = static_cast<Integer>(std::sqrt(static_cast<double>(d)));
    while ((r+1)*(r+1) <= d) ++r;
    while (r*r > d) --r;
    if (r*r != d || (s-r)%2 != 0) return 0;
    return (s-r)/2;
}

void divisors(int value, const std::vector<int>& least, std::vector<int>& out) {
    out.assign(1,1);
    auto use_factor=[&](int q) {
        const auto previous=out.size();
        int power=1;
        do {
            value/=q;
            power*=q;
            for (std::size_t i=0; i<previous; ++i) out.push_back(out[i]*power);
        } while (value%q==0);
    };
    if (value>=static_cast<int>(least.size())) {
        for (int q=2; Integer(q)*q<=value; ++q) {
            if (q<static_cast<int>(least.size()) && least[q]!=q) continue;
            if (value%q==0) use_factor(q);
        }
        if (value>1) use_factor(value);
    } else {
        while (value>1) use_factor(least[value]);
    }
}

bool find_witness(int n, const std::vector<int>& least, History& left, History& right) {
    std::vector<int> first_divisors,second_divisors;
    for (int a=1; a<=n/2; ++a) {
        Integer p = Integer(a)*(n-a);
        const int upper=static_cast<int>(std::sqrt(static_cast<double>(p)))+1;
        divisors(a,least,first_divisors);
        divisors(n-a,least,second_divisors);
        for (int f : first_divisors) for (int g : second_divisors) {
            Integer u=Integer(f)*g;
            if (u<=a || u>upper) continue;
            Integer v = p/u;
            // q>p requires a<u+v<n-a. The sum is already greater than a.
            if (u>v || u+v>=n-a) continue;
            Integer q = (u+v)*(n-u-v);
            // A pair of sum a has product at most a^2/4, already smaller than p.
            Integer x=split(n-a,q);
            if (x==0) continue;
            left={u,v,n-u-v};
            right={x,n-a-x,a};
            if (left.first()!=right.second() || left.second()!=right.first() || p>=q)
                std::abort();
            return true;
        }
    }
    return false;
}

// Independent direct enumeration of every positive ordered history up to symmetry.
bool simple_witness(int n) {
    std::map<std::pair<Integer,Integer>,bool> seen;
    for (int s=2; s<n; ++s) for (int u=1; u<=s/2; ++u) {
        Integer p = Integer(u)*(s-u), q = Integer(s)*(n-s);
        if (p==q) continue;
        if (seen.count({q,p})) return true;
        seen[{p,q}] = true;
    }
    return false;
}

// If a/(u+v)=r/d in lowest terms, then a=r*k, u+v=d*k, b=d*l, w=r*l.
// The population fixes l, and splitting d*k determines the other two rooms.
bool witness_with_ratio(int n, int r, int d, History& first, History& second) {
    Integer k = d>r ? n/(d+r)+1 : 1;
    Integer last = d>r ? (n-1)/d : (n-1)/(d+r);
    while (k<=last && (n-d*k)%r!=0) ++k;
    for (; k<=last; k+=r) {
        Integer l=(n-d*k)/r;
        Integer c=(d-r)*(k-l), together=d*k, q=c*(n-c);
        Integer u=split(together,q);
        if (!u || r*k*d*l==q) continue;
        first={r*k,d*l,c};
        second={u,together-u,r*l};
        if (first.first()!=second.second() || first.second()!=second.first()) std::abort();
        return true;
    }
    return false;
}

int gcd_int(int a, int b) {
    while (b) {
        int remainder=a%b;
        a=b;
        b=remainder;
    }
    return a;
}

int check_composite_ratio_height(int n, int height) {
    for (int h=2; h<=height; ++h) for (int i=1; i<h; ++i) {
        if (gcd_int(h,i)!=1) continue;
        for (int r : {i,h}) {
            int d=(r==i ? h : i);
            History left{},right{};
            if (!witness_with_ratio(n,r,d,left,right)) continue;
            std::cout<<n<<" minimum ratio height "<<h<<" at "<<r<<"/"<<d<<"\n"
                <<left.first_left<<" "<<left.first_right<<" "<<left.remaining<<" / "
                <<right.first_left<<" "<<right.first_right<<" "<<right.remaining<<"\n";
            return 0;
        }
    }
    std::cout<<n<<" has no witness with ratio height at most "<<height<<"\n";
    return 0;
}

struct Slope {
    int num,den;
    bool operator<(const Slope& other) const { return num*other.den<other.num*den; }
};

struct Reversal {
    History left, right;
};

bool check_family_rooms(int r, int d, Integer x, Integer y, int n, Integer scale,
                        Reversal* example=nullptr) {
    Integer coefficient=d*d-r*r;
    Integer total=coefficient*(y*y-x*x)-r*d*x*y;
    if (total!=Integer(n)*scale) std::abort();
    Integer h=coefficient*y-d*d*x, k=(d-r)*y*y-d*x*x;
    Integer first_room=r*k, first_merge=y*h, other_room=x*h, other_merge=d*k;
    if (first_room%scale || first_merge%scale || other_room%scale || other_merge%scale)
        return false;
    History left{first_room/scale,(first_merge-first_room)/scale,n-first_merge/scale};
    History right{other_room/scale,(other_merge-other_room)/scale,n-other_merge/scale};
    if (std::min({left.first_left,left.first_right,left.remaining,
                  right.first_left,right.first_right,right.remaining})<=0) return false;
    if (left.first()!=right.second() || left.second()!=right.first()) std::abort();
    if (left.first()==left.second()) return false;
    if (example) *example={left,right};
    return true;
}

Integer mod_power(Integer a, int e, int p) {
    Integer value=1;
    for (; e; e/=2, a=a*a%p)
        if (e%2) value=value*a%p;
    return value;
}

// Tonelli-Shanks with the nonresidue shared by all ratios at the same odd prime.
class PrimeRoots {
    int p, odd, twos;
    Integer unit;
public:
    explicit PrimeRoots(int prime) : p(prime), odd(prime-1), twos(0), unit(1) {
        while (odd%2==0) { odd/=2; ++twos; }
        if (twos==1) return;
        int z=2;
        while (mod_power(z,(p-1)/2,p)!=p-1) ++z;
        unit=mod_power(z,odd,p);
    }
    Integer root(Integer value) const {
        value%=p;
        if (!value) return 0;
        if (twos==1) {
            Integer x=mod_power(value,(p+1)/4,p);
            return x*x%p==value ? x : -1;
        }
        Integer power=mod_power(value,(odd-1)/2,p), x=value*power%p;
        Integer t=x*power%p, c=unit;
        int m=twos;
        while (t!=1) {
            Integer residue=t;
            int i=0;
            while (i<m && residue!=1) { residue=residue*residue%p; ++i; }
            if (i==m) return -1;
            Integer b=c;
            for (int j=1; j<m-i; ++j) b=b*b%p;
            x=x*b%p;
            c=b*b%p;
            t=t*c%p;
            m=i;
        }
        return x;
    }
};

struct Vector {
    Integer x,y;
    Integer norm() const { return x*x+y*y; }
};

void reduce_basis(Vector& u, Vector& v) {
    for (;;) {
        if (v.norm()<u.norm()) std::swap(u,v);
        const Integer size=u.norm(), dot=u.x*v.x+u.y*v.y;
        if (2*std::abs(dot)<=size) return;
        Integer q=(std::abs(dot)+size/2)/size;
        if (dot<0) q=-q;
        v.x-=q*u.x;
        v.y-=q*u.y;
    }
}

Integer inverse_mod(Integer value, int p) {
    Integer a=p, b=(value%p+p)%p, u=0, v=1;
    while (b) {
        Integer q=a/b, remainder=a-q*b, next=u-q*v;
        a=b; b=remainder; u=v; v=next;
    }
    return (u%p+p)%p;
}

// One root and one lattice suffice for r/d and d/r. Rotating (x,y) by
// 90 degrees exchanges the two roots. Negating the slope reciprocates r/d.
bool prime_ratio_pair(int p, int r, int d, const PrimeRoots& roots, Reversal& result) {
    const Integer a=Integer(d)*d-Integer(r)*r, b=Integer(r)*d;
    if (a%p==0) return false;
    Integer root=roots.root(4*a*a+b*b);
    if (root<0) return false;
    Integer slope=((root-b)%p+p)%p*inverse_mod(2*a,p)%p;
    Vector u{p,0}, v{slope,1};
    reduce_basis(u,v);
    for (int i=-3; i<=2; ++i) {
        Vector w=i==-3 ? u : Vector{v.x+i*u.x,v.y+i*u.y};
        Integer x=std::abs(w.x), y=std::abs(w.y);
        if (!x || !y || x*x>=p || y*y>=p) continue;
        // These lattice vectors are primitive in their basis. A common
        // coordinate factor would divide the determinant p, too large here.
        if ((w.x<0)!=(w.y<0)) std::swap(x,y);
        Integer scale=(a*(y*y-x*x)-b*x*y)/p;
        if (scale && check_family_rooms(r,d,x,y,p,scale,&result)) return true;
        if (scale && check_family_rooms(d,r,y,x,p,scale,&result)) return true;
    }
    return false;
}

bool prime_ratio_range(int p, int lower, int upper, Reversal& result) {
    if (p<5) return false;
    PrimeRoots roots(p);
    for (int h=std::max(2,lower); h<=upper && Integer(h)*h<p; ++h)
        for (int i=1; i<h; ++i)
            if (gcd_int(h,i)==1 && prime_ratio_pair(p,i,h,roots,result)) return true;
    return false;
}

int check_ratio_height(int n, int height) {
    for (int f=2; Integer(f)*f<=n; ++f)
        if (n%f==0) return check_composite_ratio_height(n,height);
    Reversal example{};
    if (!prime_ratio_range(n,2,height,example)) {
        std::cout<<n<<" has no witness with ratio height at most "<<height<<"\n";
        return 0;
    }
    History left=example.left, right=example.right;
    int r=int(left.first_left), d=int(right.first_left+right.first_right);
    int common=gcd_int(r,d);
    std::cout<<n<<" minimum ratio height "<<std::max(r,d)/common<<" at "
        <<r/common<<"/"<<d/common<<"\n"
        <<left.first_left<<" "<<left.first_right<<" "<<left.remaining<<" / "
        <<right.first_left<<" "<<right.first_right<<" "<<right.remaining<<"\n";
    return 0;
}

using Rooms = std::array<int,6>;

void collect_pair(int p, int r, int d, int x, int y, std::set<Rooms>& solutions) {
    Integer a=Integer(d)*d-Integer(r)*r, b=Integer(r)*d;
    Integer total=a*(Integer(y)*y-Integer(x)*x)-b*x*y;
    if (total%p) std::abort();
    Reversal result{};
    if (!total || !check_family_rooms(r,d,x,y,p,total/p,&result)) return;
    auto sorted_rooms=[](History row) {
        return std::array<int,3>{int(std::min(row.first_left,row.first_right)),
            int(std::max(row.first_left,row.first_right)),int(row.remaining)};
    };
    auto first=sorted_rooms(result.left), second=sorted_rooms(result.right);
    if (second<first) std::swap(first,second);
    solutions.insert({first[0],first[1],first[2],second[0],second[1],second[2]});
}

// Store the at most two bounded fractions for each label up to sign.
// A sign change reciprocates each fraction, so half the labels suffice.
std::set<Rooms> all_prime_pairs(int p) {
    std::set<Rooms> solutions;
    if (p<5) return solutions;
    int bound=int(std::sqrt(double(p-1)));
    while (Integer(bound+1)*(bound+1)<p) ++bound;
    while (Integer(bound)*bound>=p) --bound;
    const int width=bound+1, half=p/2;
    std::vector<int> inverse(width);
    for (int d=1; d<=bound; ++d) inverse[d]=int(inverse_mod(d,p));
    std::vector<std::array<int,2>> slots(half+1,{0,0});
    // Adjacent terms of the Farey sequence enumerate the reduced r/d below 1.
    int previous_r=0, previous_d=1, r=1, d=bound;
    while (r<d) {
        int label=int((Integer(r)*inverse[d]-Integer(d)*inverse[r])%p);
        if (label<0) label+=p;
        int packed=label<=half ? r+width*d : d+width*r;
        label=std::min(label,p-label);
        if (label>1) {
            auto& choices=slots[label];
            if (!choices[0]) choices[0]=packed;
            else if (!choices[1]) choices[1]=packed;
            else std::abort();
        }
        const int multiple=(bound+previous_d)/d;
        int next_r=multiple*r-previous_r, next_d=multiple*d-previous_d;
        previous_r=r; previous_d=d;
        r=next_r; d=next_d;
    }
    // Invert a block of labels together using its prefix products.
    const int block=4096;
    std::vector<int> prefix(block+1);
    for (int low=2; low<=half; low+=block) {
        int count=std::min(block,half-low+1);
        prefix[0]=1;
        for (int j=0; j<count; ++j) prefix[j+1]=Integer(prefix[j])*(low+j)%p;
        Integer inverse_product=inverse_mod(prefix[count],p);
        for (int j=count-1; j>=0; --j) {
            int label=low+j, partner=int(inverse_product*prefix[j]%p);
            inverse_product=inverse_product*label%p;
            int key=std::min(partner,p-partner);
            if (key<label || !slots[label][0] || !slots[key][0]) continue;
            for (int first : slots[label]) for (int second : slots[key]) {
                if (!first || !second) continue;
                int num=first%width, den=first/width, x=second%width, y=second/width;
                if (partner!=key) std::swap(x,y);
                collect_pair(p,num,den,x,y,solutions);
                collect_pair(p,den,num,y,x,solutions);
            }
        }
    }
    return solutions;
}

// For primitive r/d, the common divisor of the raw sizes divides content.
// If g divides that content, d^2*x = (d^2-r^2)*y mod g ensures integral rooms.
void mark_ratio_family(int r, int d, int low, int high, std::vector<bool>& missing) {
    int a=d*d-r*r, b=r*d;
    int content=std::abs(r*(d-r)*(r*r+r*d-d*d));
    std::vector<int> divisors_of_content;
    for (int f=1; f*f<=content; ++f) if (content%f==0) {
        divisors_of_content.push_back(f);
        if (f*f!=content) divisors_of_content.push_back(content/f);
    }
    // These open intervals of x/y are where all six raw rooms have the same sign.
    const Slope zero{0,1}, one{1,1}, edge{d,r+d};
    std::vector<std::pair<Slope,Slope>> sectors;
    if (r<d) {
        const Slope corner{d-r,r};
        sectors.push_back({zero,std::min(edge,corner)});
        Slope lower=std::max(edge,std::min(one,corner)), upper=std::max(one,corner);
        if (lower<upper) sectors.push_back({lower,upper});
    } else {
        sectors.push_back({zero,edge});
    }
    auto form_at=[=](Slope t) {
        return std::abs(double(Integer(a)*(t.den*t.den-t.num*t.num)
            -Integer(b)*t.num*t.den)/(t.den*t.den));
    };
    for (int g : divisors_of_content) {
        // d is invertible modulo g. These small moduli make a one-time scan cheap.
        int slope=0;
        while ((Integer(d)*d*slope-a)%g!=0) ++slope;
        for (const auto& sector : sectors) {
            const double minimum=std::min(form_at(sector.first),form_at(sector.second));
            const int bound=static_cast<int>(std::sqrt(double(high)*g/minimum))+2;
            for (int y=1; y<=bound; ++y) {
                int lower=int(Integer(y)*sector.first.num/sector.first.den)+1;
                int upper=int((Integer(y)*sector.second.num-1)/sector.second.den);
                int x0=lower+int((Integer(slope)*y-lower)%g);
                if (x0<lower) x0+=g;
                if (x0>upper) continue;
                // F(x,y)/g is quadratic as x advances by g along this row.
                Integer total=(Integer(a)*(Integer(y)*y-Integer(x0)*x0)-Integer(b)*x0*y)/g;
                Integer step=-Integer(a)*(2*x0+g)-Integer(b)*y;
                for (int x=x0; x<=upper; x+=g) {
                    Integer n=std::abs(total);
                    if (n>=low && n<=high && missing[int(n)-low]) {
                        if (check_family_rooms(r,d,x,y,int(n),total>0 ? g : -g))
                            missing[int(n)-low]=false;
                    }
                    total+=step;
                    step-=Integer(2)*a*g;
                }
            }
        }
    }
}

std::vector<int> least_factors(int limit) {
    std::vector<int> least(limit+1);
    for (int p=2; p<=limit; ++p) if (least[p]==0) {
        for (int j=p; j<=limit; j+=p) if (least[j]==0) least[j]=p;
    }
    return least;
}

int prime_sweep(int low, int high, int height) {
    auto least=least_factors(std::min(high,1000000));
    std::vector<bool> missing(high-low+1,true);
    for (int q=2; Integer(q)*q<=high; ++q) if (least[q]==q) {
        Integer start=std::max(Integer(q)*q,((Integer(low)+q-1)/q)*q);
        for (Integer n=start; n<=high; n+=q) missing[n-low]=false;
    }
    const int primes=std::count(missing.begin(),missing.end(),true);
    for (int h=2; h<=height; ++h) for (int i=1; i<h; ++i) {
        if (gcd_int(h,i)!=1) continue;
        mark_ratio_family(i,h,low,high,missing);
        mark_ratio_family(h,i,low,high,missing);
    }
    int remainder=std::count(missing.begin(),missing.end(),true);
    std::cout<<"Primes "<<primes<<", certified by room formulas "<<primes-remainder
        <<", sent to individual prime checks "<<remainder<<std::endl;
    int failures=0;
    int by_ratio=0;
    for (int p=low; p<=high; ++p) if (missing[p-low]) {
        Reversal example{};
        if (prime_ratio_range(p,height+1,96,example)) { ++by_ratio; continue; }
        History left{},right{};
        if (!find_witness(p,least,left,right)) {
            std::cout<<"Exceptional prime "<<p<<std::endl;
            ++failures;
        }
    }
    std::cout<<"Additional primes certified by individual ratios "<<by_ratio
        <<", sent to exhaustive search "<<remainder-by_ratio<<std::endl;
    std::cout<<low<<" to "<<high<<": verified "<<primes-failures<<" of "<<primes
        <<" primes, exceptions "<<failures<<std::endl;
    return failures ? 1 : 0;
}

#include "pair_sweep.hpp"
#include "golden_census.hpp"

int main(int argc, char** argv) {
    if (argc==3 && std::string(argv[1])=="--golden-shapes") {
        return golden::shape_records(std::atoi(argv[2]));
    }
    if (argc==3 && (std::string(argv[1])=="--golden-census" || std::string(argv[1])=="--golden-pairs")) {
        return golden::run(std::atoi(argv[2]),std::string(argv[1])=="--golden-pairs");
    }
    if ((argc==3 || argc==5) && std::string(argv[1])=="--all-prime-counts") {
        const int limit=std::atoi(argv[2]);
        return pair_sweep::run(limit,argc==5 ? std::atoi(argv[3]) : 2,
                                argc==5 ? std::atoi(argv[4]) : limit);
    }
    if (argc==2 && std::string(argv[1])=="--prime-counts") {
        int p;
        while (std::cin>>p) {
            if (p<2 || p>200000000) return 2;
            for (int f=2; Integer(f)*f<=p; ++f) if (p%f==0) return 2;
            auto solutions=all_prime_pairs(p);
            std::set<std::pair<Integer,Integer>> slips;
            for (const auto& rooms : solutions) {
                Integer first=Integer(rooms[0])*rooms[1], second=Integer(rooms[3])*rooms[4];
                slips.insert(std::minmax(first,second));
            }
            std::cout<<p<<","<<solutions.size()<<","<<slips.size()<<"\n";
        }
        return std::cin.eof() ? 0 : 2;
    }
    if (argc==3 && std::string(argv[1])=="--prime-pairs") {
        const int p=std::atoi(argv[2]);
        if (p<2 || p>200000000) return 2;
        for (int f=2; Integer(f)*f<=p; ++f) if (p%f==0) return 2;
        auto solutions=all_prime_pairs(p);
        for (const auto& rooms : solutions) {
            for (int i=0; i<6; ++i) std::cout<<(i ? " " : "")<<rooms[i];
            std::cout<<"\n";
        }
        std::cerr<<solutions.size()<<" unordered pairs at "<<p<<std::endl;
        return 0;
    }
    if (argc==5 && std::string(argv[1])=="--prime-sweep") {
        const int low=std::atoi(argv[2]), high=std::atoi(argv[3]), height=std::atoi(argv[4]);
        if (low<2 || high<low || high>1000000000 || height<1 || height>40) return 2;
        return prime_sweep(low,high,height);
    }
    if (argc==4 && std::string(argv[1])=="--ratio-height") {
        const int n=std::atoi(argv[2]), height=std::atoi(argv[3]);
        if (n<3 || n>1000000000 || height<1 || height>n) return 2;
        return check_ratio_height(n,height);
    }
    const int limit = argc>=2 ? std::atoi(argv[1]) : 10000;
    const bool reduction = argc==3 && std::string(argv[2])=="--prime-reduction";
    if (limit<3 || limit>2000000) return 2;
    if (reduction && limit!=13991) return 2;
    auto least=least_factors(limit);
    std::vector<bool> qualifies(limit+1,false);
    int count=0, primes=0, prime_good=0;
    int block=limit<=1000 ? 100 : 1000;
    std::vector<int> missing;
    for (int n=3; n<=limit; ++n) {
        if (!qualifies[n]) {
            History left{}, right{};
            if (find_witness(n,least,left,right)) {
                // Scale all six rooms by j/n for each multiple j.
                for (int j=n; j<=limit; j+=n) qualifies[j]=true;
                if (n==18) {
                    std::cout<<"18-person witness "<<left.first_left<<" "<<left.first_right
                        <<" "<<left.remaining<<" / "<<right.first_left<<" "
                        <<right.first_right<<" "<<right.remaining<<"\n";
                }
            }
        }
        if (n<=150) assert(simple_witness(n)==qualifies[n]);
        if (qualifies[n]) ++count;
        else missing.push_back(n);
        if (least[n]==n) {
            ++primes;
            if (qualifies[n]) ++prime_good;
        }
        if (n%block==0 || n==limit) {
            std::cout<<n<<" ambiguous "<<count<<" primes "<<prime_good<<"/"<<primes
                <<" exceptions "<<missing.size();
            if (missing.size()<=45) for (int x : missing) std::cout<<" "<<x;
            std::cout<<std::endl;
            count=primes=prime_good=0;
            missing.clear();
        }
    }
    if (reduction) {
        std::set<int> boundary;
        for (int b=1; b<=limit; ++b) if (!qualifies[b]) {
            for (int p=2; p<=limit; ++p) if (!qualifies[p] && least[p]==p) {
                if (b*p>limit) boundary.insert(b*p);
            }
        }
        for (int n : boundary) {
            History left{},right{};
            if (!find_witness(n,least,left,right)) {
                std::cout<<"Boundary failure "<<n<<std::endl;
                return 1;
            }
        }
        std::cout<<"Prime reduction confirmed for "<<boundary.size()
            <<" distinct products, largest "<<*boundary.rbegin()<<std::endl;
    }
}

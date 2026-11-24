#include <cstdio>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

// Arithmetic of epsilon in the two real embeddings of Z[phi].
namespace golden {
struct Class {
    int exponent, unit_sign;
    Integer norm;
};

// For z = a + b phi, |conjugate(z)| >= |z| iff -b(2a+b) >= 0.
bool conjugate_larger(Integer a,Integer b) {
    return b*(2*a+b)<=0;
}

Class classify(int j,int h) {
    const Integer norm=Integer(h)*h-Integer(h)*j-Integer(j)*j;
    const bool ramified=norm%5==0;
    Integer a=h,b=-j;
    int k=0;
    while (conjugate_larger(b,a+b)) {
        Integer next=a+b;
        a=b; b=next; ++k;
    }
    while (!conjugate_larger(a,b)) {
        Integer next=b-a;
        b=a; a=next; --k;
    }
    const int parity=k%2 ? -1 : 1;
    return {k,ramified ? parity : -parity,parity*(ramified ? norm/(-5) : norm)};
}

// Index the four epsilon values by the complementary opening room,
// in increasing order of final room and then of opening room.
std::array<Class,4> classes(int p,Reversal rooms) {
    if (rooms.left.remaining>rooms.right.remaining) std::swap(rooms.left,rooms.right);
    std::array<Class,4> result;
    int index=0;
    for (auto history : {rooms.left,rooms.right}) {
        if (history.first_left>history.first_right) std::swap(history.first_left,history.first_right);
        int den=int(history.remaining==rooms.left.remaining ?
                    p-rooms.right.remaining : p-rooms.left.remaining);
        for (Integer opening : {history.first_left,history.first_right}) {
            int g=gcd_int(int(opening),den);
            result[index++]=classify(int(opening)/g,den/g);
        }
    }
    return result;
}

struct PrimeStats {
    std::array<int,5> counts{};
    Integer minimum=0;
};

// Emit the two short opening fractions that reconstruct a complete reversal.
// Each record holds three little-endian 24-bit integers: p, r + 4096*d, x + 4096*y.
int shape_records(int limit) {
    if (limit<2 || limit>10000000) return 2;
#ifdef _WIN32
    if (_setmode(1,_O_BINARY)<0) return 1;
#endif
    const auto least=least_factors(5*limit/4+1);
    pair_sweep::enumerate(limit,2,limit,least,[&](int p,const Reversal& rooms) {
        auto packed=[](Integer num,Integer den) {
            int g=gcd_int(int(num),int(den));
            return int(num/g+4096*(den/g));
        };
        int a=packed(rooms.left.first_left,p-rooms.right.remaining);
        int b=packed(rooms.right.first_left,p-rooms.left.remaining);
        unsigned char record[9];
        int i=0;
        for (int field : {p,a,b}) {
            for (int shift : {0,8,16}) record[i++]=static_cast<unsigned char>(field>>shift);
        }
        if (std::fwrite(record,1,sizeof(record),stdout)!=sizeof(record)) std::exit(1);
    });
    return std::fflush(stdout)==0 ? 0 : 1;
}

int label_bin(int p,Integer c,Integer w) {
    // min(c/w,w/c) in [0,p), divided into ten equal intervals.
    auto quotient=[&](Integer num,Integer den) {
        Integer a=p,b=den,u=0,v=num;
        while (b) {
            Integer q=a/b,next=a%b,coef=u-q*v;
            a=b; b=next; u=v; v=coef;
        }
        return (u%p+p)%p;
    };
    return int(10*std::min(quotient(c,w),quotient(w,c))/p);
}

int run(int limit,bool individual) {
    if (limit<2 || limit>10000000) return 2;
    const auto least=least_factors(5*limit/4+1);
    std::vector<int> prime_index(limit+1);
    int nprimes=0;
    for (int p=2;p<=limit;++p) if (least[p]==p) prime_index[p]=nprimes++;
    std::vector<PrimeStats> stats(individual ? 0 : nprimes);
    std::map<std::array<int,3>,Integer> distribution;
    Integer labels[2][10][2]{};
    if (individual) {
        std::cout<<"prime,c,w,k1,sign1,norm1,k2,sign2,norm2,k3,sign3,norm3,k4,sign4,norm4\n";
    }
    pair_sweep::enumerate(limit,2,limit,least,[&](int p,const Reversal& rooms) {
        const auto four=classes(p,rooms);
        Integer c=std::min(rooms.left.remaining,rooms.right.remaining);
        Integer w=std::max(rooms.left.remaining,rooms.right.remaining);
        if (individual) {
            std::cout<<p<<","<<c<<","<<w;
            for (const Class& row : four) std::cout<<","<<row.exponent<<","<<row.unit_sign<<","<<row.norm;
            std::cout<<"\n";
            return;
        }
        auto& prime=stats[prime_index[p]];
        int units=0;
        for (const Class& row : four) {
            Integer norm=std::abs(row.norm);
            if (norm==1) ++units;
            if (!prime.minimum || norm<prime.minimum) prime.minimum=norm;
            ++distribution[{row.exponent,row.unit_sign,norm==1 ? 0 : (row.norm<0 ? -1 : 1)}];
        }
        ++prime.counts[units];
        ++labels[p>1000000][label_bin(p,c,w)][units!=0];
    });
    if (individual) return 0;
    std::cout<<"prime,units0,units1,units2,units3,units4,min_denominator_norm\n";
    for (int p=2;p<=limit;++p) if (least[p]==p) {
        const auto& s=stats[prime_index[p]];
        std::cout<<p;
        for (int n : s.counts) std::cout<<","<<n;
        std::cout<<","<<s.minimum<<"\n";
    }
    std::cerr<<"class,k,unit_sign,norm_group,choices\n";
    for (const auto& row : distribution) {
        const auto& key=row.first;
        std::cerr<<"class,"<<key[0]<<","<<key[1]<<","<<key[2]<<","<<row.second<<"\n";
    }
    std::cerr<<"label,above_million,decile,unit_free,unit_present\n";
    for (int band=0;band<2;++band) for (int bin=0;bin<10;++bin)
        std::cerr<<"label,"<<band<<","<<bin<<","<<labels[band][bin][0]<<","<<labels[band][bin][1]<<"\n";
    return 0;
}
}

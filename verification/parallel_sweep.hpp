// Optional OpenMP certificate sweep. A prime is cleared only after the six
// positive rooms and both handshake products have been verified.
#include <atomic>
#include <cstdint>
#include <omp.h>

namespace parallel_sweep {

using Word=std::uint64_t;

int run(Integer low,Integer high,int height,int threads) {
    const Integer maximum=sizeof(ProductInteger)>sizeof(Integer)?20000000000LL:3000000000LL;
    if (low<3 || high<low || high>maximum || height<2 || height>32
        || threads<1 || threads>64) return 2;
    const Integer first=low|1;
    if (first>high) { std::cout<<"No odd primes in interval\n"; return 0; }
    const Integer size=(high-first)/2+1;
    std::vector<Word> initial((size+63)/64,~Word(0));
    if (size%64) initial.back()=(Word(1)<<(size%64))-1;
    const auto least=least_factors(int(std::sqrt(double(high)))+2);
    for (int q=3; Integer(q)*q<=high; q+=2) if (least[q]==q) {
        Integer n=std::max(Integer(q)*q,((first+q-1)/q)*q);
        if (!(n&1)) n+=q;
        for (;n<=high;n+=2*q) {
            const Integer ix=(n-first)/2;
            initial[ix/64]&=~(Word(1)<<(ix%64));
        }
    }
    std::vector<std::atomic<Word>> flags(initial.size());
    Integer primes=0;
    for (std::size_t i=0;i<initial.size();++i) {
        flags[i].store(initial[i],std::memory_order_relaxed);
        primes+=__builtin_popcountll(initial[i]);
    }
    std::vector<Word>().swap(initial);
    auto missing=[&](Integer n) {
        if (!(n&1)) return false;
        const Integer ix=(n-first)/2;
        return bool((flags[ix/64].load(std::memory_order_relaxed)>>(ix%64))&1);
    };
    auto clear=[&](Integer n) {
        const Integer ix=(n-first)/2;
        flags[ix/64].fetch_and(~(Word(1)<<(ix%64)),std::memory_order_relaxed);
    };
    std::vector<std::pair<int,int>> ratios;
    if (size<=4096) height=1;
    for (int d=2;d<=height;++d) for (int r=1;r<d;++r) if (gcd_int(r,d)==1) {
        ratios.emplace_back(r,d);
        ratios.emplace_back(d,r);
    }
    omp_set_num_threads(threads);
    std::cout<<"Primes "<<primes<<", bulk opening ratios "<<ratios.size()<<std::endl;
    #pragma omp parallel for schedule(dynamic)
    for (int i=0;i<int(ratios.size());++i)
        mark_ratio_family(ratios[i].first,ratios[i].second,low,high,missing,clear);

    std::vector<Integer> remaining;
    for (std::size_t i=0;i<flags.size();++i) {
        Word word=flags[i].load(std::memory_order_relaxed);
        while (word) {
            remaining.push_back(first+2*(Integer(64)*i+__builtin_ctzll(word)));
            word&=word-1;
        }
    }
    std::cout<<"Certified by bulk room checks "<<primes-Integer(remaining.size())
             <<", passed to individual checks "<<remaining.size()<<std::endl;
    for (const auto& range : {std::pair<int,int>{height+1,96},{97,384},{385,2048}}) {
        std::vector<unsigned char> unresolved(remaining.size(),0);
        #pragma omp parallel for schedule(dynamic,8)
        for (int i=0;i<int(remaining.size());++i) {
            Reversal witness{};
            unresolved[i]=!prime_ratio_range(remaining[i],range.first,range.second,witness);
        }
        std::vector<Integer> next;
        for (std::size_t i=0;i<remaining.size();++i)
            if (unresolved[i]) next.push_back(remaining[i]);
        std::cout<<"Heights "<<range.first<<" to "<<range.second<<" certified "
                 <<remaining.size()-next.size()<<", unresolved "<<next.size()<<std::endl;
        remaining.swap(next);
        if (remaining.empty()) break;
    }
    for (Integer p:remaining) std::cout<<"Unresolved prime "<<p<<"\n";
    std::cout<<low<<" to "<<high<<" certified "<<primes-Integer(remaining.size())
             <<" of "<<primes<<" primes"<<std::endl;
    return remaining.empty()?0:1;
}
} // namespace parallel_sweep

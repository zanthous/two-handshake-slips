// Enumerate prime populations together using the content of each rational shape.
// Included after the room verifier, integer types and least-factor sieve.
#include <limits>

namespace pair_sweep {
Integer floor_div(Integer a, Integer b) { // b > 0
    return a/b-(a%b<0);
}

Integer integer_root(Integer a) {
    Integer r=static_cast<Integer>(std::sqrt(static_cast<double>(a)));
    while ((r+1)*(r+1)<=a) ++r;
    while (r*r>a) --r;
    return r;
}

// Invert the small coefficient modulo a possibly 14-digit content.
Integer slope_for_content(int a, int d, Integer content) {
    if (content==1) return 0;
    Integer x=content, y=d*d, u=0, v=1;
    while (y) {
        Integer q=x/y, next=x%y, coefficient=u-q*v;
        x=y; y=next; u=v; v=coefficient;
    }
    if (x!=1) std::abort();
    Integer step=(u%content+content)%content, result=0;
    for (int k=std::abs(a); k; k/=2) {
        if (k%2) result=(result+step)%content;
        step=(2*step)%content;
    }
    return a<0 && result ? content-result : result;
}

void append_factors(int value, const std::vector<int>& least, std::vector<Integer>& divisors) {
    while (value>1) {
        int prime=least[value], power=1;
        std::size_t before=divisors.size();
        do {
            power*=prime;
            value/=prime;
            for (std::size_t i=0; i<before; ++i) divisors.push_back(divisors[i]*power);
        } while (value%prime==0);
    }
}

std::array<int,3> fraction_key(int num, int den) {
    int g=gcd_int(num,den);
    return {std::max(num,den)/g,num/g,den/g};
}

// Every primitive vector in the positive K by K square of x = slope*y (mod g)
// is visited. The caller rejects any additional nonprimitive candidates.
template<class Visit>
void bounded_vectors(Integer g, Integer slope, int K, Visit visit) {
    if (g<=K) {
        int first=0;
        for (int y=1; y<=K; ++y) {
            first+=int(slope);
            if (first>=g) first-=int(g);
            for (int x=first ? first : int(g); x<=K; x+=int(g)) visit(x,y);
        }
        return;
    }
    Vector prev{g,0}, u{slope,1};
    const Integer root=integer_root(g);
    while (u.x>root) {
        Integer q=prev.x/u.x;
        Vector next{prev.x%u.x,prev.y-q*u.y};
        prev=u; u=next;
    }
    // Successive Euclidean remainders form a basis, with |u.x|, |u.y| <= sqrt(g).
    Vector v=prev;
    if (u.x*v.y-u.y*v.x<0) { v.x=-v.x; v.y=-v.y; }
    Integer shift=floor_div(u.x*v.x+u.y*v.y+u.norm()/2,u.norm());
    v.x-=shift*u.x; v.y-=shift*u.y;
    Integer low=floor_div(-std::max<Integer>(u.y,0)*K,g);
    Integer high=(u.x+std::max<Integer>(-u.y,0))*K/g;
    for (Integer j=low; j<=high; ++j) {
        if (j==0) {
            if (u.x>0 && u.y>0 && u.x<=K && u.y<=K) visit(int(u.x),int(u.y));
            continue; // Other multiples of this vector cannot be primitive.
        }
        Integer first=std::numeric_limits<Integer>::min(), last=std::numeric_limits<Integer>::max();
        auto constrain=[&](Integer a,Integer offset) {
            if (a>0) {
                first=std::max(first,-floor_div(offset-1,a));
                last=std::min(last,floor_div(K-offset,a));
            } else if (a<0) {
                first=std::max(first,-floor_div(K-offset,-a));
                last=std::min(last,floor_div(offset-1,-a));
            } else if (offset<1 || offset>K) {
                first=1; last=0;
            }
        };
        constrain(u.x,j*v.x); constrain(u.y,j*v.y);
        for (Integer i=first; i<=last; ++i) visit(int(i*u.x+j*v.x),int(i*u.y+j*v.y));
    }
}

template<class Visit>
void count_ratio(int r, int d, int limit, int L, const std::vector<int>& least,
                 std::vector<Integer>& divisors, Visit& visit) {
    const int a=d*d-r*r, b=r*d, height=std::max(r,d);
    const int difference=std::abs(d-r), quadratic=std::abs(r*r+r*d-d*d);
    const Integer content=Integer(r)*difference*quadratic;
    const Integer residue=slope_for_content(a,d,content);
    divisors.assign(1,1);
    append_factors(r,least,divisors);
    append_factors(difference,least,divisors);
    append_factors(quadratic,least,divisors);
    // A lower bound for |F|/max(x,y)^2 over the positive seating sectors.
    // On either side of t=1 the minimum occurs at a sector endpoint.
    int minimum=std::min(std::abs(a),b);
    auto endpoint=[&](Integer x,Integer y) {
        Integer v=std::max(x,y);
        Integer magnitude=std::abs(a*(y*y-x*x)-b*x*y);
        minimum=std::min(minimum,int(magnitude/(v*v)));
    };
    endpoint(d,r+d);
    if (r<d) endpoint(d-r,r);
    const Integer least_g=(Integer(minimum)*height*height+limit-1)/limit;
    const Integer greatest_g=Integer(d*d+std::abs(a))*L;
    const std::array<int,3> first_key{height,r,d};
    for (Integer g : divisors) {
        if (g<least_g || g>greatest_g) continue;
        int bound=L;
        if (minimum && g<minimum) bound=int(integer_root(Integer(limit)*g/minimum));
        bounded_vectors(g,residue%g,bound,[&](int x,int y) {
            const int other_height=std::max(x,y);
            if (other_height<height || (other_height==height && std::array<int,3>{other_height,x,y}<=first_key)) return;
            Integer total=Integer(a)*(Integer(y)*y-Integer(x)*x)-Integer(b)*x*y;
            Integer n=std::abs(total)/g;
            if (n<=Integer(other_height)*other_height || n>limit || least[int(n)]!=n) return;
            if (gcd_int(x,y)!=1) return;
            if (total%g) std::abort();
            Reversal out{};
            if (!check_family_rooms(r,d,x,y,int(n),total<0 ? -g : g,&out)) return;
            if (first_key>=fraction_key(int(out.left.first_right),int(n-out.right.remaining))) return;
            if (std::array<int,3>{other_height,x,y}>=
                fraction_key(int(out.right.first_right),int(n-out.left.remaining))) return;
            visit(int(n),out);
        });
    }
}

template<class Visit>
void enumerate(int limit,int first_height,int last_height,const std::vector<int>& least,Visit visit) {
    const int L=int(integer_root(limit-1));
    std::vector<Integer> divisors;
    for (int h=first_height; h<=std::min(last_height,L); ++h) {
        for (int i=1; i<h; ++i) if (gcd_int(h,i)==1) {
            count_ratio(i,h,limit,L,least,divisors,visit);
            count_ratio(h,i,limit,L,least,divisors,visit);
        }
    }
}

int run(int limit,int first_height,int last_height) {
    if (limit<2 || limit>10000000 || first_height<2 || last_height<first_height) return 2;
    // |r*r+r*d-d*d| <= 5 L^2/4.
    auto least=least_factors(5*limit/4+1);
    std::vector<int> counts(limit+1);
    enumerate(limit,first_height,last_height,least,[&](int p,const Reversal&) { ++counts[p]; });
    for (int p=2; p<=limit; ++p) if (least[p]==p) std::cout<<p<<","<<counts[p]<<"\n";
    return 0;
}
}

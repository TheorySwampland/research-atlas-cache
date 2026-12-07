// Magnetic four-point sectors on the same pair of FK and parity samples.
#define DOUBLE_FK_PARITY_NO_MAIN
#include "double_fk_parity.cpp"

struct Sector {
    bool direct = false, compulsory = false, bulk = false, one_relay = false;
};

struct RelayProbe {
    int w;
    Components red, blue, common, joined;
    QuotientMandatory cut;
    vector<unsigned char> visit, compulsory, near, red_contacts, blue_contacts;
    vector<int> seen, forbidden, queue, head, next;
    int search_id = 0, region_id = 0;
    explicit RelayProbe(const Layer& layer)
        : w(layer.s.width), red(layer.s.size), blue(layer.s.size),
          common(layer.s.size), joined(layer.s.size), cut(layer.s.size),
          visit(layer.s.size), compulsory(layer.s.size), near(layer.s.size),
          red_contacts(layer.s.size), blue_contacts(layer.s.size), seen(layer.s.size),
          forbidden(layer.s.size), head(layer.s.size,-1), next(layer.s.size) {}

    void mark_near(int endpoint) {
        int radius = (w + 15) / 16 - 1;
        int x0 = endpoint % w, y0 = endpoint / w % w, z0 = endpoint / (w*w);
        for (int dx = -radius; dx <= radius; ++dx)
            for (int dy = -radius + std::abs(dx); dy <= radius - std::abs(dx); ++dy) {
                int h = radius - std::abs(dx) - std::abs(dy);
                for (int dz = -h; dz <= h; ++dz) {
                    int x = x0+dx, y = y0+dy, z = z0+dz;
                    if (x >= 0 && x < w && y >= 0 && y < w && z >= 0 && z < 2*w)
                        near[common.root((z*w+y)*w+x)] = 1;
                }
            }
    }

    bool avoid(const Layer& layer, const Adjacency& adj) {
        if (forbidden[layer.x] == region_id || forbidden[layer.y] == region_id) return false;
        queue.clear();
        queue.push_back(layer.x);
        seen[layer.x] = ++search_id;
        for (size_t i = 0; i < queue.size(); ++i) {
            int u = queue[i];
            if (u == layer.y) return true;
            for (int j = 0; j < adj.degree[u]; ++j) {
                int e = adj.links[u][j];
                if (!layer.s.open[e]) continue;
                auto [x,y] = layer.s.edges[e];
                int v = x+y-u;
                if (seen[v] == search_id || forbidden[v] == region_id) continue;
                queue.push_back(v);
                seen[v] = search_id;
            }
        }
        return false;
    }

    bool detour(int d, int radius, const Layer& a, const Layer& b, const Adjacency& adj) {
        ++region_id;
        for (int u = head[d]; u >= 0; u = next[u]) {
            int x0 = u % w, y0 = u / w % w, z0 = u / (w*w);
            for (int z = std::max(0,z0-radius); z <= std::min(2*w-1,z0+radius); ++z)
                for (int y = std::max(0,y0-radius); y <= std::min(w-1,y0+radius); ++y)
                    for (int x = std::max(0,x0-radius); x <= std::min(w-1,x0+radius); ++x)
                        forbidden[(z*w+y)*w+x] = region_id;
        }
        return avoid(a,adj) && avoid(b,adj);
    }

    std::array<bool,9> measure(const Layer& a, const Layer& b, const Adjacency& adj) {
        red.reset(); blue.reset(); common.reset(); joined.reset();
        for (size_t e = 0; e < a.s.edges.size(); ++e) {
            auto [u,v] = a.s.edges[e];
            bool shared = a.s.open[e] && b.s.open[e];
            if (shared) common.join(u,v);
            if (a.s.odd[e]) red.join(u,v);
            if (b.s.odd[e]) blue.join(u,v);
            if (shared || a.s.odd[e] || b.s.odd[e]) joined.join(u,v);
        }
        for (auto vec : {&visit,&compulsory,&near,&red_contacts,&blue_contacts})
            std::fill(vec->begin(),vec->end(),0);
        for (int endpoint : {a.x,a.y,b.x,b.y}) mark_near(endpoint);
        cut.trace(a,adj,common);
        for (int d : cut.answer) compulsory[d] |= 1;
        cut.trace(b,adj,common);
        for (int d : cut.answer) compulsory[d] |= 2;
        int ar = red.root(a.x), br = blue.root(b.x);
        if (ar != red.root(a.y) || br != blue.root(b.y)) std::abort();
        std::fill(head.begin(),head.end(),-1);
        for (int u = 0; u < a.s.size; ++u) {
            int d = common.root(u);
            next[u] = head[d]; head[d] = u;
            if (red.root(u) == ar) visit[d] |= 1;
            if (blue.root(u) == br) visit[d] |= 2;
        }
        Sector sector;
        bool radius_one = false, radius_two = false;
        for (int d = 0; d < a.s.size; ++d) {
            if (visit[d] != 3) continue;
            sector.direct = true;
            sector.compulsory |= compulsory[d] != 0;
            sector.bulk |= !near[d];
            if (!compulsory[d] && !radius_two && detour(d,1,a,b,adj)) {
                radius_one = true;
                radius_two = detour(d,2,a,b,adj);
            }
        }
        bool complete = joined.root(a.x) == joined.root(b.x);
        if (sector.direct && !complete) std::abort();
        if (complete && !sector.direct) {
            for (int u = 0; u < a.s.size; ++u) {
                auto mark = visit[common.root(u)];
                if (!mark) continue;
                // A neutral component suffices iff it touches both marked D neighborhoods.
                auto& ra = red_contacts[red.root(u)];
                auto& rb = blue_contacts[blue.root(u)];
                ra |= mark;
                rb |= mark;
                if (ra == 3 || rb == 3) { sector.one_relay = true; break; }
            }
        }
        return {complete,sector.compulsory,sector.direct && !sector.compulsory,
                sector.one_relay,complete && !sector.direct && !sector.one_relay,
                sector.bulk && !sector.compulsory,sector.bulk,radius_one,radius_two};
    }
};

int main(int argc,char** argv) {
    if (argc != 5) return 1;
    int w = std::stoi(argv[1]), chain = std::stoi(argv[2]);
    int warm = std::stoi(argv[3]), steps = std::stoi(argv[4]);
    if (w < 8 || w > 64 || w%8 || chain < 0 || warm < 0 || steps < 1) return 1;
    Points f;
    for (auto block : windows(w,2*w))
        for (auto site : block) f[0].push_back({site.v,site.weight*.5});
    f[1] = f[0];
    Bits seed = 0x951e371aa5ULL + 6670283ULL*w + 2091049ULL*chain;
    Layer a(w,2*w,seed^0x991725a5ULL,chain%2==0);
    Layer b(w,2*w,seed^0x48cca019ULL,chain%2!=0);
    Adjacency adj(a.s);
    RelayProbe probe(a);
    for (int step = 0; step < warm; ++step) { a.s.sweep(); b.s.sweep(); }
    std::array<double,9> sum{};
    double mass = 0;
    for (int step = 0; step < steps; ++step) {
        a.trace(f,adj); b.trace(f,adj);
        double q = a.q*b.q;
        auto event = probe.measure(a,b,adj);
        if (int(event[0]) != int(event[1])+event[2]+event[3]+event[4]) std::abort();
        mass += q;
        for (size_t i=0; i<sum.size(); ++i) sum[i] += q*event[i];
    }
    std::cout << w << '\t' << chain << '\t' << warm << '\t' << steps
              << std::setprecision(16) << '\t' << mass;
    for (double s : sum) std::cout << '\t' << s;
    std::cout << '\n';
}

#pragma once

class FaceHistogram {
    std::array<std::vector<int>, 3> open_sites;

  public:
    void clear() {
        for (auto &list : open_sites)
            list.clear();
    }

    void opened(int a, int b, int L) {
        const int area = L * L;
        const int site = std::min(a, b), delta = std::abs(b - a);
        int axis, coordinate;
        if (delta == area) {
            axis = 0;
            coordinate = site / area;
        } else if (delta == L) {
            axis = 1;
            coordinate = site / L % L;
        } else if (delta == 1) {
            axis = 2;
            coordinate = site % L;
        } else {
            throw std::logic_error("native central bond has the wrong lattice stride");
        }
        if (coordinate != L / 2 - 1)
            throw std::logic_error("native central bond lies off the middle plane");
        open_sites[axis].push_back(site);
    }

    void write(std::ostream &out, Forest &native, const std::vector<int> &seam_root,
               const std::vector<int> &dense, const std::vector<int> &bare_mass,
               int L, int previous_root_open) const {
        const int n = static_cast<int>(bare_mass.size()), s = L / 4, area = L * L;
        const std::array strides{area, L, 1};
        using Six = std::array<int, 6>;
        std::vector<Six> source(n), target(n);
        std::vector<std::array<int, 3>> cross(n);
        auto component = [&](int site) {
            const int g = dense[native.root(site)];
            if (g < 0)
                throw std::logic_error("native central or target cluster lost its seam representative");
            return g;
        };

        int root_open = 0;
        for (int axis = 0; axis < 3; ++axis) {
            if (open_sites[axis].size() > static_cast<std::size_t>(area))
                throw std::logic_error("more open center bonds than their physical capacity");
            root_open += static_cast<int>(open_sites[axis].size());
            for (int low : open_sites[axis]) {
                const int g = component(low);
                if (g != component(low + strides[axis]))
                    throw std::logic_error("a recorded open middle bond separates native clusters");
                ++cross[g][axis];
            }
            for (int direction = 0; direction < 2; ++direction) {
                const int face = 2 * axis + direction, plane = 2 * s - 1 + direction;
                for (int i = 0; i < L; ++i)
                    for (int j = 0; j < L; ++j) {
                        const int site = plane * strides[axis] + i * strides[(axis + 1) % 3] +
                                         j * strides[(axis + 2) % 3];
                        ++source[component(site)][face];
                    }
            }
        }
        if (root_open != previous_root_open)
            throw std::logic_error("raw middle bonds disagree with the native root-open count");

        for (int v = 0; v < n; ++v) {
            const int i = seam_root[v], g = component(i);
            const std::array tile{i / area / s, i / L % L / s, i % L / s};
            for (int axis = 0; axis < 3; ++axis) {
                if (tile[axis] == 0 || tile[axis] == 3) {
                    const int face = 2 * axis + static_cast<int>(tile[axis] == 0);
                    target[g][face] += bare_mass[v];
                }
            }
        }

        struct Bin {
            int face, opens, sites;
            std::int64_t weight;
        };
        std::vector<Bin> bins;
        Six totals{};
        for (int g = 0; g < n; ++g)
            for (int face = 0; face < 6; ++face) {
                const int c = source[g][face], m = target[g][face], opened = cross[g][face / 2];
                totals[face] += c;
                if (opened > c)
                    throw std::logic_error("a cluster uses more central crossings than its source sites");
                if (!c || !m)
                    continue;
                if (!opened)
                    throw std::logic_error("a face cluster reaches the far slab without an open crossing");
                bins.push_back({face, opened, c, static_cast<std::int64_t>(c) * m});
            }
        for (int count : totals)
            if (count != area)
                throw std::logic_error("wrong number of physical source sites on a center plane");

        auto key = [](const Bin &v) { return std::tuple{v.face, v.opens, v.sites}; };
        std::sort(bins.begin(), bins.end(), [&](const Bin &a, const Bin &b) { return key(a) < key(b); });
        for (const auto &list : open_sites)
            out << ',' << list.size();
        for (std::size_t i = 0; i < bins.size();) {
            std::size_t end = i + 1;
            auto b = bins[i];
            while (end < bins.size() && key(bins[end]) == key(b))
                b.weight += bins[end++].weight;
            out << ',' << b.face << ',' << b.opens << ',' << b.sites << ',' << b.weight;
            i = end;
        }
    }
};

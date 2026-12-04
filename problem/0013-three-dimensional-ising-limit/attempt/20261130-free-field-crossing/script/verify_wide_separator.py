"""Exact determinant and conditional-pair response on open 3x3 Ising squares."""

from fractions import Fraction as F
import json

import sympy as sp

from verify_lattice_angular_response import Slab, packet, multiply


class OpenSquare(Slab):
    """Use the nine-spin transfer, replacing transverse periodic edges by open ones."""

    def __init__(self, horizontal, vertical, noncorner_vertical):
        h,v = F(horizontal),F(vertical)
        self.size = 512
        self.vertical_equal, self.vertical_unequal = v.numerator,v.denominator
        self.noncorner = F(noncorner_vertical)
        edges = [(3*y+x,3*y+x+1) for y in range(3) for x in range(2)]
        edges += [(3*y+x,3*y+x+3) for y in range(2) for x in range(3)]
        self.weights = []
        for state in range(self.size):
            unequal = sum(((state >> i) ^ (state >> j)) & 1 for i,j in edges)
            self.weights.append(h.numerator**(len(edges)-unequal)*h.denominator**unequal)

    def transfer(self, vector):
        a,b = self.vertical_equal,self.vertical_unequal
        if self.noncorner==F(a,b):
            return super().transfer(vector)
        result = list(vector)
        for bit in range(9):
            u,v = (a,b) if bit in (0,2,6,8) else (self.noncorner.numerator,self.noncorner.denominator)
            gap = 1 << bit
            for block in range(0,self.size,2*gap):
                for i in range(block,block+gap):
                    x,y = result[i],result[i+gap]
                    result[i],result[i+gap] = u*x+v*y,v*x+u*y
        return result


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def chiral_orbit_check(response):
    group = []
    for mirror in (False,True):
        for turns in range(4):
            mapping = []
            for y in range(3):
                for x0 in range(3):
                    x,z = (2-x0 if mirror else x0),y
                    for _ in range(turns):
                        x,z = 2-z,x
                    mapping.append(x+3*z)
            group.append(((-1 if mirror else 1),mapping))
    todo = set(range(512))
    compatible_orbits = 0
    while todo:
        initial = min(todo)
        images = {}
        for sign,mapping in group:
            row = sum(((initial>>i)&1)<<k for i,k in enumerate(mapping))
            for new in (row,row^511):
                images.setdefault(new,set()).add(sign)
                assert response[new] == sign*response[initial]
        if len(images[initial])==1:
            compatible_orbits += 1
        todo -= images.keys()
    return compatible_orbits


def check(horizontal,vertical,depth,noncorner_vertical=None):
    if noncorner_vertical is None:
        noncorner_vertical = vertical
    slab = OpenSquare(horizontal,vertical,noncorner_vertical)
    corners = [(0,0),(2,0),(2,2),(0,2)]
    # Integer profiles are four times the requested packets. Restore the
    # physical normalization of each moment when reporting below.
    packets = [packet(x,y,weights) for weights in [(4,1),(1,4)] for x,y in corners]
    def boundary(poly):
        vector = slab.boundary(poly)
        for _ in range(depth//2-2):
            vector = [w*v for w,v in zip(slab.weights, slab.transfer(vector))]
        return vector
    base = boundary({(0,0):1})
    reflected = slab.transfer(base)
    partition = dot(base,reflected)
    vectors = [boundary(term) for term in packets]
    reflected_vectors = [slab.transfer(v) for v in vectors]
    cross = [[F(dot(a,b),partition) for b in reflected_vectors] for a in vectors]
    def dipole(i,j,axis_a=0,axis_b=0):
        a,b = 4*i+axis_a,4*j+axis_b
        return cross[a][b]+cross[a+2][b+2]-cross[a+2][b]-cross[a][b+2]
    gram = [[dipole(i,j) for j in range(2)] for i in range(2)]
    for i in range(2):
        for j in range(2):
            assert gram[i][j] == dipole(i,j,1,1) and dipole(i,j,0,1)==0
    wick_u = 2*(gram[0][0]*gram[1][1]-gram[0][1]**2)
    terms = [(i,4+(i+1)%4,1) for i in range(4)]
    terms += [((i+1)%4,4+i,-1) for i in range(4)]
    pair_vectors = [boundary(multiply(packets[i],packets[j])) for i,j,_ in terms]
    signs = [s for _,_,s in terms]
    conditional_num = [dot(signs,col) for col in zip(*pair_vectors)]
    pair_means = [F(dot(v,reflected),partition) for v in pair_vectors]
    assert dot(pair_means,signs) == 0
    conditional_var = sum(F(n*n*r,z) for n,r,z in zip(conditional_num,reflected,base))/partition
    assert (conditional_var>0) == (noncorner_vertical!=1)
    chiral_dimension = chiral_orbit_check(conditional_num)
    # Certificate uses positive-window Wick sums and the near-cut response.
    denominator = F(0)
    opposite_denominator = F(0)
    signed_wick = F(0)
    wick_table = []
    for m,(i,j,s) in enumerate(terms):
        row = []
        for n,(k,l,t) in enumerate(terms):
            wick = pair_means[m]*pair_means[n]+cross[i][k]*cross[j][l]+cross[i][l]*cross[j][k]
            row.append(wick)
            if s*t==1:
                denominator += wick
            else:
                opposite_denominator += wick
            signed_wick += s*t*wick
        wick_table.append(row)
    assert signed_wick==wick_u>0
    certificate = max(0,wick_u-conditional_var)/denominator
    perimeter = [0,1,2,5,8,7,6,3]
    def chiral_bond(row):
        return sum((-1)**(i+((row>>x)^(row>>perimeter[(i+1)%8]))%2)
                   for i,x in enumerate(perimeter))
    bond_numerator = [z*chiral_bond(row) for row,z in enumerate(base)]
    bond_reflected = slab.transfer(bond_numerator)
    bond_gram = F(dot(bond_numerator,bond_reflected),partition)
    bond_response = F(dot(conditional_num,bond_reflected),partition)
    assert bond_gram>=0 and (bond_gram>0 or bond_response==0)
    projected = bond_response**2/bond_gram if bond_gram else F(0)
    opposite_certificate = max(0,projected-wick_u)/opposite_denominator
    # Add the same nearest-neighbor bond sum on every lower layer.
    bond_by_state = [chiral_bond(row) for row in range(512)]
    depth_vectors = []
    def extend(vector):
        return [w*v for w,v in zip(slab.weights,slab.transfer(vector))]
    envelope = slab.weights
    for t in range(depth//2):
        insertion = [v*b for v,b in zip(envelope,bond_by_state)]
        for _ in range(depth//2-1-t):
            insertion = extend(insertion)
        depth_vectors.append(insertion)
        envelope = extend(envelope)
    assert depth_vectors[-1] == bond_numerator
    depth_reflected = [slab.transfer(row) for row in depth_vectors]
    susceptibility = sp.Matrix([[F(dot(x,y),partition) for y in depth_reflected] for x in depth_vectors])
    responses = sp.Matrix([F(dot(conditional_num,y),partition) for y in depth_reflected])
    indices = list(susceptibility.rref()[1])
    single_depth = [F(responses[t]**2/susceptibility[t,t]) if susceptibility[t,t] else F(0)
                    for t in range(depth//2)]
    pair_h = susceptibility[:2,:2]
    pair_r = responses[:2,:]
    first_two = (F((pair_r.T*pair_h.inv()*pair_r)[0])
                 if pair_h.det()!=0 else max(single_depth[:2]))
    fitted = F(0)
    if indices:
        active = susceptibility.extract(indices,indices)
        coefficients = active.inv()*responses[indices,:]
        assert susceptibility[:,indices]*coefficients==responses
        fitted = F((responses[indices,:].T*coefficients)[0])
    assert fitted>=max(first_two,*single_depth) and single_depth[-1]==projected
    multi_certificate = max(0,fitted-wick_u)/opposite_denominator
    # Independent audits below may use target four-packet moments.
    actual_u = F(dot(conditional_num,slab.transfer(conditional_num)),partition)
    assert 0<=actual_u<=conditional_var and (actual_u>0)==(noncorner_vertical!=1)
    ceiling = max(0,wick_u-actual_u)/denominator
    opposite_ceiling = max(0,actual_u-wick_u)/opposite_denominator
    assert fitted<=actual_u and opposite_certificate<=multi_certificate<=opposite_ceiling
    assert certificate <= ceiling
    reflected_pairs = [slab.transfer(v) for v in pair_vectors]
    best = F(0)
    best_opposite = F(0)
    signed_deficit = F(0)
    for m,s in enumerate(signs):
        for n,t in enumerate(signs):
            physical = F(dot(pair_vectors[m],reflected_pairs[n]),partition)
            wick = wick_table[m][n]
            assert physical<=wick
            signed_deficit += s*t*(wick-physical)
            if s*t==1:
                best = max(best,1-physical/wick)
            else:
                best_opposite = max(best_opposite,1-physical/wick)
    assert signed_deficit==wick_u-actual_u and ceiling<=best and opposite_ceiling<=best_opposite
    return {"layers":depth,"in_plane_edge_ratio":str(horizontal),"corner_vertical_edge_ratio":str(vertical),
            "noncorner_vertical_edge_ratio":str(noncorner_vertical),
            "same_sign_four_packet_count":32,
            "two_det_K":str(wick_u/256),"conditional_variance":str(conditional_var/256),
            "positive_wick_denominator":str(denominator/256),
            "conditional_variance_over_two_det_K":str(conditional_var/wick_u),
            "physical_chiral_norm_over_two_det_K":str(actual_u/wick_u),
            "chiral_boundary_space_dimension":chiral_dimension,
            "nonzero_chiral_boundary_states":sum(n!=0 for n in conditional_num),
            "certified_normalized_deficit":str(certificate),
            "ceiling_from_physical_chiral_norm":str(ceiling),
            "opposite_wick_denominator":str(opposite_denominator/256),
            "cut_chiral_bond_susceptibility":str(bond_gram),
            "cut_chiral_bond_response":str(bond_response/16),
            "cut_bond_projection_over_two_det_K":str(projected/wick_u),
            "opposite_sign_cut_bond_certificate":str(opposite_certificate),
            "all_lower_bond_layers":list(range(depth//2)),
            "independent_bond_responses":len(indices),
            "physical_bond_responses":[str(F(v)/16) for v in responses],
            "bond_susceptibility":[[str(v) for v in row] for row in susceptibility.tolist()],
            "single_bond_depth_projection_over_two_det_K":[str(v/wick_u) for v in single_depth],
            "first_two_bond_depth_projection_over_two_det_K":str(first_two/wick_u),
            "opposite_sign_first_two_bond_certificate":str(max(0,first_two-wick_u)/opposite_denominator),
            "all_depth_bond_projection_over_two_det_K":str(fitted/wick_u),
            "opposite_sign_all_depth_bond_certificate":str(multi_certificate),
            "opposite_sign_ceiling_from_physical_chiral_norm":str(opposite_ceiling),
            "largest_opposite_sign_ordinary_deficit_over_wick":str(best_opposite),
            "largest_audited_ordinary_deficit_over_wick":str(best)}


if __name__=="__main__":
    results = [check(h,v,d) for h,v,d in [(F(3,2),F(3,2),6),(2,2,6),(2,2,8)]]
    bottlenecks = [check(2,2,6,w) for w in (1,F(201,200),F(101,100))]
    assert F(bottlenecks[1]["certified_normalized_deficit"]) > F(43654,10**16)
    assert F(bottlenecks[2]["certified_normalized_deficit"])==0 < F(bottlenecks[2]["ceiling_from_physical_chiral_norm"])
    assert all(F(row["ceiling_from_physical_chiral_norm"])==0 for row in results)
    assert F(results[0]["opposite_sign_cut_bond_certificate"])==0
    assert F(results[0]["opposite_sign_all_depth_bond_certificate"])>F(10159509,10**13)
    assert F(results[1]["opposite_sign_cut_bond_certificate"])>F(28595,10**11)
    assert F(results[2]["opposite_sign_cut_bond_certificate"])>F(213469,10**14)
    print(json.dumps({"status":"pass","transverse_graph":"open 3x3 square",
                      "outer_two_depth_profiles":[["1","1/4"],["1/4","1"]],
                      "uniform_slabs":results,"corner_dominated_slabs":bottlenecks},indent=2))

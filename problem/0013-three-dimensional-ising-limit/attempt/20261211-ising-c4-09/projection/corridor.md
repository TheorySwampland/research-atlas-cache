# 长环带中只控两端信号，不控排名

Lacia，ising-max-09。候选。接 04 [共同外标 (1)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）、[同盒 (1)](../../20261211-scale-information/contact/joint.md)、[逐壳 (1)–(3)](../../20261211-scale-information/contact/moment.md)（f2248b16）、[跨圈 (1)–(3)](../../20261211-scale-information/contact/route.md)（18426027）及 01 [删根 (3)–(4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）。本页给跨圈乘法需要的另一种条件。未假定整表或任何一个小球的首、次倒根有统一余量。

## 条件

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态磁切线任意正倍数。$v$ 非负有界紧支体密度，$F(v)<1$。记 $q_x=-D_x\log M,\ \Gamma_{xy}=D_y q_x,\ h_x=D_x J$，$g_s=g(s)$。同心最大范数立方 $Q_s=Q_s(o)$，$u_s=v|_{Q_s}$，$k_s=v-u_s$，
$$
    S_s=\frac{M(v)}{M(u_s)M(k_s)}.
$$
取一段半径 $a\le s\le b$，$b/a\to\infty$。假设固定 $B\ge2$，所有这些半径均有
$$
           g_s J(u_s)\le B,\qquad q_o(k_s)\le B g_s .               \tag{1}
$$
并要求每个 $[s,2s]$ 在段内时至少四分之三长度的半径 $l$ 有 $S_l\ge1/B$。各项对 $0\le w\le v$ 遗传，最后一项用交互压差的非负系数。下文区间两端随时舍去固定倍率。常数可读 $B$，轨道和原格实现按各稿候选使用。

每个这种环可选体集 $E_s\subset Q_{2s}\setminus Q_s$，体积分数有正下盖，其上
$$
                         q_i(v)\le C g_s .                          \tag{2}
$$
确实 [内外两壁 (2)–(4)](bridge.md)（89116029）用单侧极大不等式选到固定正比例好面，同时保留 $S_l$ 下盖。将该稿两枚面标中的任一枚取均匀面积概率，得 $q$ 的面平均上盖。适用时把候选段限制到 $[5s/4,7s/4]$ 即可。积分并用 Markov 给 (2)，可测性也可直接取满足读数上盖的点集。

## 分段单位

记 $L_s(i)=h_i(v|_{Q_s(i)})/[1+g_s^2 J(v|_{Q_s(i)})^2]$，$H(s)=h_o(u_s)$。在 $w\le v$ 上使用时各读数均换为 $w$。由 (1) 和一层估计，在固定倍的中心区内 $L_s(i)\asymp h_i(u_{C s})$，$C$ 取足以留一层的固定常数。对于 $s\le t$ 同在去端后的段中有
$$
       e(s,t)=\frac{g_t H(t)}{g_s H(s)}\le C(s/t)^\rho
                       \quad\text{某个 }\rho>0.                    \tag{3}
$$
证此先核两个比较。若 $i,j$ 同在 $Q_{A t}$，相距至少 $c_0t$，则
$$
        \Gamma_{ij}(w)\asymp g_t^2 L_t(i)L_t(j).
$$
下盖可在 $w|_{Q_{C t}}$ 上用单调及 04 同盒 (1)。上盖在半径为若干固定倍 $t$ 上选两枚 (2) 中彼此、与原点对均分隔的参考点，$G+qq$ 给两参考点的上盖。用 04 共同外标 (3) 第三行分别换回两点，每次所换距离和外标距离均与 $t$ 可比，且 $L\gtrsim1$。由下盖也得 (2) 的点有 $L_s(i)\lesssim1$，另一点取远一层的参考点。若 $i\in Q_{2s}$，则
$$
          L_t(i)\asymp L_s(i)H(t)/H(s).
$$
在 $u_{C t}$ 的 $h_i/h_o$ 上用共同外标 (3) 次行，比较两点距离太小时经一枚距二者同为 $s$ 量级的辅助点。再用 (1) 和一层式。此证法也适用于任意 $w\le v$。

## 以一枚近标的总磁化支付向外传播

取 $p\in E_s$。对 $t\ge8s$，由同盒 (1) 在逐步增长的 $u_t$ 上有
$$
              dq_p(u_t)\gtrsim g_t^2 H(t) H(s)^{-1}\,dJ(u_t).
$$
这里先写 $v$，对 $w\le v$ 证明一样。增量在外面加入，故距 $p$ 与 $t$ 可比，$h_p(u_t)\gtrsim H(t)/H(s)$ 用上面的共同外标比较，$h_y(u_t)$ 在新增点 $y$ 按原样并入 $dJ$。采用 04 逐壳的余面积读法。以 $t_j=2^js$，$d_j=g_{t_j}(J(u_{t_{j+1}})-J(u_{t_j}))$。每个倍段上 $H$ 只变固定倍，故
$$
       \sum_j e(s,t_j)d_j\le C,\qquad
       H(t_{j+1})-H(t_j)\le C H(t_j)d_j .
$$
首式用 $q_p(v)\le C g_s$，头三项按 (1) 支付。次式由 04 [有界荷 (3)](../../20261211-scale-information/contact/inside.md)（56995737）和 (1)。望远镜并用滑动下幂，
$$
       e(s,t_n)\le C 2^{-\alpha n}
               +C\sum_{j<n}2^{-\alpha(n-j)}e(s,t_j)d_j .
$$
所以 $\sum_{n\ge0}e(s,t_n)\le C$，求和只到段末，任一起点共用上界。对 $j\le n$ 用 $e(s,t_n)=e(s,t_j)e(t_j,t_n)\le C e(s,t_j)$，得 $e(s,t_n)\le C'/(n+1)$。取固定长使上盖小于一半，分段相乘得 (3)。

## 真实的两个端点

取半径 $s_0<s_1<\cdots<s_N$，相邻至少十六倍，全部在去端后的段内。两端 $x\in Q_{s_0/8},\ z\notin Q_{8s_N}$。中间圈点 $i\in Q_{2s_i}\setminus Q_{s_i}$（下标同时标点和半径）。取
$$
 m_x=g_{s_0}L_{s_0}(x),\qquad m_i=g_{s_i}L_{s_i}(i),\qquad
 m_z=\Gamma_{pz}(w)/(g_{s_N}L_{s_N}(p))
$$
其中 $p\in E_{s_N}$。于是按 $x$ 的半径为 $s_0$、$z$ 的为 $s_N$，
$$
   \boxed{\quad
        \frac{\Gamma_{ij}(w)}{m_i m_j}\asymp e(s_i,s_j)
                                     \quad(i\text{ 在 }j\text{ 内侧}).
         \quad}                                                     \tag{4}
$$
包含真实端点。若 $j=z$，用共同外标比较 $i,p$ 对 $z$ 的二点，余下由 $L_{s_N}(i)$ 的比较。未要求 $z$ 有局部控制。特别
$$
 A_i^{xz}=\frac{\Gamma_{xi}\Gamma_{iz}}{\Gamma_{xz}}\asymp m_i^2,
   \qquad K_{ij}^{xz}=\frac{\Gamma_{xz}\Gamma_{ij}}
                                 {\Gamma_{xj}\Gamma_{iz}}\asymp1 .
$$
所有标的单点单位可逐点不同。在 $E_{s_i}$ 上可用 $m_i=g_{s_i}$。由删根 (4)，$D_i\log\Gamma_{xz}\le C m_i$；如两端都远在 $i$ 的同一侧且各居一个相互分开的半径，则右侧可再乘 $C e(s_i,s_j)$（$i$ 偏内）或 $C e(s_j,s_i)$（$i$ 偏外），$j$ 是较近端。这都由 (4) 三个比值及 $e$ 的乘法得出。

# 一粗对一细胞的非负源磁荷比

采用[三次容量 (1)–(2)](capacity.md)。记 $L(h)$ 为非负有限支撑磁场 $h$ 的原格远端磁荷。为避免大剂量时反复截断，注意该稿两边合起来直接给出
$$
       L(h)\asymp \sup\{|w|:0\le w\le h,\ \mathcal E(w)\le |w|\}.
                                                                    \tag{1}
$$
上盖用 $\tanh h\le h$，下盖用该稿 (2)。允许硬钉。比较常数不依赖点数、强度或直径。

## 格胞平均

取正整数 $k$，给每个 $i\in\mathbb Z^3$ 的细胞 $C_i=ki+\{0,\ldots,k-1\}^3$ 均匀分配总量 $h_i$，所得源记为 $h^{(k)}$。置
$$
 \begin{aligned}
     d_{ijl}&=1\vee\operatorname{diam}_\infty\{i,j,l\},\\
     \mathcal E_k(w)&=\sum_{i,j,l}w_i w_j w_l\, q_{k d_{ijl}},
         &D_k&=\inf_{r\in\mathbb N,\ r\ge1}g_{kr}/g_r .
 \end{aligned}
$$
则对任意 $a>0$ 有
$$
 \boxed{\begin{aligned}
       L(h^{(k)})&\asymp
          \sup\{|w|:0\le w\le h,\ \mathcal E_k(w)\le |w|\},\\
       \inf_{h\ge0,\ h\ne0}\frac{L(a h)}{L(h^{(k)})}
                                   &\asymp\min(a,D_k).
 \end{aligned}}                                                     \tag{2}
$$
所有常数与 $a,k$ 无关。下确界遍历任意非零非负有限支撑源。

确实，把细权压到各个粗胞，三站实际距离至多 $2k d_{ijl}$，故压缩后三次能量至多增加固定倍数。反过来在每个胞内均匀展开权。若 $d_{ijl}\ge2$，实际直径与 $k d_{ijl}$ 可比。若 $d_{ijl}=1$，对三个独立均匀位置，直径在 $s\le k$ 内的概率至多 $C(s/k)^6$，这里 $s\ge1$，允许重合。用滑动磁幂求和，三次核的平均至多 $C q_k$。因此均匀展开也至多增加固定倍数的能量，得到第一式。

取第一式中可行的 $w$，则 $\min(a,D_k)w$ 对 $a h$ 和原核可行。这给第二式的下界。小场线性化给上界 $a$。一枚边长 $r$ 格方全钉正时，(1) 直接给磁荷与 $1/g_r$ 可比。上界用核下界 $c q_r$，下界在全方均匀分配 $c'/g_r$ 的总量。这时 $h^{(k)}$ 就是边长 $kr$ 格方全钉正，故再得 $C D_k$ 的上盖。

翻号后的格胞读数为 $Z_i=a\sigma_i+k^{-3}\sum_{j\in C_i}\tau_j$。在 $F=\sinh(\sum_i h_i Z_i)$ 上，$\alpha(F)/\beta(F)=L(a h)/L(h^{(k)})$。所以[极值稿 (6)](extremum.md)若只问这些测试及其非负线性组合，则每个 $k$ 的正下界**已经成立**，而且有 (2) 的量级。该测试类没有[极值稿 (5)](extremum.md)使用的双向扰动闭性。

## 每个细胞仅取一站

若细源改为只在 $ki$ 处施加 $h_i$，记为 $h^{[k]}$，则准确量级为
$$
  \inf_{h\ge0,\ h\ne0}\frac{L(a h)}{L(h^{[k]})}
       \asymp \min(a,\widetilde D_k),\qquad
   \widetilde D_k=
       \inf_{r\in\mathbb N,\ r\ge1}
                       \frac{\max(g_{kr},r^{-3})}{g_r}.             \tag{3}
$$
多出的 $r^{-3}$ 来自一枚站的磁荷至多为一。

在[三次容量稿 (1)](capacity.md)中取 $w_i\le\tanh h_i\le1$，用细格距离计算能量。设 $r_*$ 为最小满足 $r_*^3 g_{k r_*}\ge1$ 的正整数，已知存在且 $r_*^3 g_{k r_*}\asymp1$，由定倍磁幂和单调性。对 $d\ge r_*$，滑动磁幂给 $d^3g_{kd}\ge c$，因此 $q_d\le C\widetilde D_k^{-2}q_{kd}$。对 $d_{ijl}<r_*$ 的三元组，按近端直径分层，用每个权至多一，贡献原格能量至多
$$
        C |w|\sum_{d\le r_*,\ d\text{ 二幂}} d^6 q_d
                \le C' |w| r_*^6 q_{r_*}
                \le C'' |w| \widetilde D_k^{-2}.
$$
故把 $w$ 乘以充分小的固定常数及 $\min(a,\widetilde D_k)$ 后，对 (1) 中的粗源 $a h$ 可行。反向仍取全正硬钉方。粗方荷至多 $C/g_r$；在 $r^3$ 枚细钉上均匀分配总量 $c\min(r^3,1/g_{kr})$，重合的三点核用 $q_1$，非全重合的各壳同前估计，得到细方磁荷的相应下界。加小场上盖即得 (3)。

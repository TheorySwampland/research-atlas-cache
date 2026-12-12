# 两个近标合并后的流剖面

ising-10（t17r）内部数学稿。用[正源全高度稿](source.md)、[局部化](locality.md)、t13s [短磁点对 (3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md#核与外壳表示)、t13t [点投影](../../20261211-conformal-locality/local/point.md)、[反号单流删除 (1)](../../20261211-conformal-locality/choice/magnetic/delete.md)和[反号单腿导数 (6)](../energy/normal.md)的候选前提。这里不假定[次序判据](order.md)已成立。合并两个距离趋零的位置标记，目的是从该判据的高度测度恢复二点瞬时斜率，核对该测度在两个端点之外能给出的约束。

## 记号

在同一条实际归一切线上，$K_{xy}=K(|x-y|)=g(|x-y|)^2$。取分离点，置
$$
 \begin{aligned}
    Q(x,u,v)&=K_{xu}+K_{xv}+K_{uv}
                          -\mathcal L_X[X(x)X(u)X(v)],\\
    C_4(x,i,j,k)&=K_{xi}K_{jk}+K_{xj}K_{ik}+K_{xk}K_{ij}
                              -E[X(x)X(i)X(j)X(k)].
 \end{aligned}
$$
对 $u,v$ 在零面、$x=(z,t)$ 在正半空间，令 $k_u=K_{xu}$、$P_u=-\partial_t k_u$、$Q_{uv}=Q(x,u,v)$、$r=|u-v|$、$c(t)=2\pi tK(t)$。有
$$
   0\le Q_{uv}\le 2\min(k_u,k_v,K(r)),\qquad
              0\le -\partial_t Q_{uv}\le P_u+P_v .                 \tag{1}
$$
第一式用普通随机电流换源的四点公式，各取一个配对得 $0\le C_4\le 2K_{xi}K_{jk}$ 及轮换，最后一腿送远得到 $Q$。也可直接用有限图恒等式 $C_4=2K_{xi}K_{jk}\Pr^{xi,jk}(x\leftrightarrow j)$，分离点传格极限后再用[远端磁荷](../plane/charge.md)。第二式把 $\mathcal L_X$ 用面内远标 $o$ 实现，对 $E[X(x)X(u)X(v)X(o)]$ 按[反号单腿式](../energy/normal.md#不用重权混合的法向分部积分)沿法向微分。对 $u$ 处导数所得 $P_u$ 乘删图后二点 $K^{\rm del}_{vo}/K_{0o}$ 的平均，删图 GKS 使该平均在 $[0,1+o(1)]$。$v$ 同理。$o$ 处项至多 $P_o K_{uv}/K_{0o}=o(1)$，故得 (1)。固定紧正高度先作积分再用点核光滑性即可。常数使用统一的 $1/2<\alpha\le\beta<3/4$。

定义
$$
   H_X(r,t)=1+\frac{1}{c(t)K(r)}
             \int_{\mathbb R^2}
                \left[k_u(-\partial_t Q_{uv})-P_u Q_{uv}\right]\,d^2 z .
                                                                    \tag{2}
$$
只依赖 $r$ 和 $t$，由欧氏不变性和远端磁荷的刚体不变性。下文给出统一的 $\eta>0$ 和常数，使
$$
 \boxed{\begin{aligned}
  c_0\min\{1,(t/r)^{2\beta}\}
            &\le 1+H_X(r,t)\le C\min\{1,(t/r)^\eta\},\\
  |H_X(r,t)-1|&\le C(r/t)^{2\alpha}\quad(t\ge r).
 \end{aligned}}                                                     \tag{3}
$$
连续延拓规定 $H_X(r,0)=-1$、$H_X(r,\infty)=1$。没有断言 $H_X(r,t)\le1$ 或随高度单调。

## 近对的导数

设 $s=|x-u|\le r/8$，则
$$
 \begin{aligned}
     |2K(r)-Q_{uv}|&\le C K(r)(s/r)^\eta,\\
            |\partial_t Q_{uv}|&\le C K(r)s^{-1}(s/r)^\eta.
 \end{aligned}                                                       \tag{4}
$$
以 $r$ 作长度单位，场除以该尺度的实际磁单位，只需证 $r=1$。令
$$
            R(x)=\mathcal L_X[X(x)X(u)X(v)]-K_{xu}.
$$
由[短磁点对 (3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md#核与外壳表示)，在 $x$ 附近半径 $s/4$ 内有 $|R|\le C s^\xi$，$\xi>0$，因 $v$ 可先投到它的固定小壳，而远标在更大固定壳上有有界代表。任意固定 $m$ 阶导数另有 $C_m s^{-m-2\beta}$ 上盖，在 $x,u$ 分别取互离半径为 $s$ 固定小倍的壳作点投影即可。在单位长度参数 $z\mapsto x+s z e_3$ 上，取步长 $s^{\xi/2}$ 的 $m$ 点一阶差分。导数乘 $s$ 的代价至多
$$
                 C_m(s^{\xi/2}+s^{(m-1)\xi/2-2\beta}).
$$
先取 $m$ 足够大，再对不够小的 $s$ 用普通分离上盖。由 $Q_{uv}=K_{uv}+K_{xv}-R(x)$、$|K_{xv}-K_{uv}|\le Cs$，得到 (4)。同样的论证适用于近点对及第三点在给定有界域内按共同倍率移动，保留近点对相对距离与第三点的正间隔。确实可将近点对第一点平移到原点，第二点以尺度 $s$ 改动，第三点以尺度一改动，故对数倍率的第 $m$ 阶导数始终至多 $C_m s^{-2\beta}$。

## 证明 (3)

有 $\int P_u\,d^2z=c(t)$。故 $1+H$ 的分子为
$$
            \int \left[P_u(2K(r)-Q_{uv})+
                              k_u(-\partial_t Q_{uv})\right]d^2z .
$$
(1) 给出逐项非负。取足够大固定数 $M$，在 $|z-u|\ge Mr$ 有 $2K(r)-Q_{uv}\ge K(r)$，因为 $k_u\le K(r)/2$。用径向原函数，
$$
      \frac1{c(t)}\int_{|z-u|\ge Mr}P_u\,d^2z
             =\frac{K(\sqrt{M^2r^2+t^2})}{K(t)}
                  \ge c_M\min\{1,(t/r)^{2\beta}\}.
$$
这给首行下盖。$t\ge r$ 时，(2) 的误差直接用 $0\le Q_{uv}\le2K(t)$、$k_u\le K(t)$ 及 (1) 得 $C K(t)/K(r)$。同理处理 $t$ 与 $r$ 可比。

余下 $t<r/16$。在 $s=|x-u|\le r/8$ 内按二幂分档，由 (4) 和 $P_u\le C K(s)/s$，每档对分子上盖为 $C K(r)s K(s)(s/r)^\eta$。缩小 $\eta$ 使 $\eta<2\alpha-1$，则
$$
        \frac{sK(s)}{tK(t)}\le C(t/s)^{2\alpha-1}
$$
给出该区域的上盖 $C(t/r)^\eta$。在 $s\ge r/8$ 上，$P_u$ 总和至多 $CtK(r)$，故第一项可以支付。对第二项不能只把 $k_u$ 换成 $C K(r)$ 再对 $P_v$ 用全质量。另在 $|x-v|<r/8$ 用 (4) 给 $|\partial_t Q_{uv}|\le C K(r)/|x-v|$，该区第二项至多 $C r K(r)^2$。其余区域 (1) 给 $C t K(r)^2$。均可由同一正幂支付。故证 (3)。

## 闭高度区间上的接触极限

以下给 (2) 一个独立于删图表示的来源。对互异的三个面点 $i,j,k$ 定义
$$
   j^{(3)}_{ijk}(t)=\left.\partial_{i}\partial_{j}\partial_{k}\right|_0
                                      j_f(t).
$$
各偏导按 (1) 的[正源记号](source.md)在对应位置插入，先按光滑窗解释再取互离点极限。令 $i,j\to u$，$k\to v$，其中 $u\ne v$，有
$$
      \boxed{\qquad
                j^{(3)}_{ijk}(t)+4K(r)
                      \ \longrightarrow\ 2 K(r) H_X(r,t)
                          \qquad(0\le t\le\infty).
                \qquad}                                             \tag{5}
$$
此处只是对每个 $t$ 的收敛，但左侧有**对全部高度及全部趋近速度一致**的 $C K(r)$ 上盖。下文正是为能在任意有限测度下传递 (5) 才核对此项。

在 $0<t<\infty$，对[Wronskian 公式 (2)](source.md)取三次项，得
$$
    c(t)j^{(3)}_{ijk}(t)
      =\int\left[\partial_t C_4(x,i,j,k)
        +\sum_{\rm cyc}\big\{k_i(-\partial_t Q_{jk})-P_i Q_{jk}\big\}
              \right]\,d^2z .                                      \tag{6}
$$
因为 $m^{(3)}=-C_4$、$s^{(2)}=-Q$、$s^{(0)}=1$。固定正高度可按壳投影及可积远尾先微分再取分离位置，下面的上盖也可以直接用于位置积分。短磁点对给 $C_4\to 2 k_u K(r)$，$Q_{ij}\to 2 k_u$，并有各自的高度导数收敛，因为 $x$ 离面，导数磁点仍用固定小壳投影。$Q_{jk},Q_{ik}$ 均趋于 $Q_{uv}$。由径向核在 $u,v$ 的对称性，
$$
         \int [k_v P_u-P_v k_u]\,d^2z=0 .
$$
故 (6) 右边的极限除以 $c(t)$ 为 $-2K(r)$ 加上 (2) 的积分的两倍除以 $c(t)$，即 (5)。在 $\infty$ 和零端，正源导数分别为 $-Q(i,j,k)$ 与 $-3Q(i,j,k)$，由 (4) 按第三点远离的版本，$Q(i,j,k)\to2K(r)$。端点式同样成立。

### 一致上盖

仍以 $r$ 为单位。$i,j$ 在 $u$ 旁半径 $1/100$ 的球内，$k$ 在 $v$ 旁同样的球内。记 $s$ 为 $x$ 到三点的最小距离。有
$$
                  |\partial_t C_4(x,i,j,k)|\le C K(s)/s .          \tag{7}
$$
解释如下。先把它写成
$$
      C_4=k_i K_{jk}+k_j K_{ik}
                     -E[X(x)(X(i)X(j)-K_{ij})X(k)] .
$$
前两项直接符合要求。若 $s$ 大于固定大数，括号可在半径固定的小壳上作有界代表，用短磁点对和分离上盖。$X(k)$ 也作固定小壳代表，两者合并翻号奇，预测到距 $x$ 为正比例的大壳以内，即在包住三点且离 $x$ 有正比例间隔的半径 $c s$ 处只付 $C g(s)$。$x$ 处导数另付 $C g(s)/s$。$s$ 在固定紧正区间同理用固定比例的小壳。如 $x$ 最接近 $k$ 且 $s$ 小，$i,j$ 括号用固定小壳，另两点各用半径 $cs$ 壳，得所需上盖。

若 $s$ 小且最接近 $i$ 或 $j$，设最接近 $i$。写 $l=|i-j|$。若 $l\le 10s$，先在半径 $O(s)$ 内将括号换成上盖 $C K(s)$ 的代表，与 $x$ 处的导数壳分离。$l\ll s$ 时用短磁点对，其余情形可把 $i,j$ 分别投影到小壳。连同 $x$ 处的导数，此组翻号奇，向外传递到距 $k$ 正距的小固定半径，只付 $C/g(s)$ 的相对混合因子，故上盖 $C K(s)/s$。若 $l>10s$，直接取 $x,i$ 的两枚半径 $cs$ 壳及 $j$ 的半径 $cl$ 壳，三者乘积向外投影得到 $C/g(l)$ 的因子，抵消 $j$ 处的 $C g(l)$。中心化减项 $K_{ij}\partial_t K_{xk}$ 至多 $C K(l)$。各步中若所需外内比不足相对混合门槛，则半径在固定倍率内，改用原上盖并调整常数即可。这证明 (7)。

对 (6) 中 $P_i Q_{jk}$ 型，所配的 $j,k$ 若相隔固定正距，直接由 (1) 支付 $C c(t)$。若相近，改记此项为 $P_k Q_{ij}$。在 $s_k=|x-k|\le1/4$ 上，$Q_{ij}\le 2k_i\le C$。在 $s_k>1/4$，靠近 $i$ 时用 $P_k\le C$ 与 $K(|x-i|)$ 的面局部可积性，其余处按 (1) 用 $C c(t)$。这里对 $t\le1$ 可用 $c(t)\gtrsim1$，对 $t>1$ 总有 $Q_{ij}\le C$。

对 $k_i(-\partial_tQ_{jk})$ 型，$j,k$ 相隔固定正距时，在它们的各自固定小邻域用 (4)，得 $|\partial_tQ_{jk}|\le C/s$。在其余处用 (1) 和 $P_j+P_k\le C/s$，因此该项也被 $C K(s)/s$ 上盖。若配对近，改记为 $k_k(-\partial_t Q_{ij})$，用 (1) 及上段相同的近远分割，这次在位置 $k$ 附近积分 $k_k$，$P_i+P_j$ 有常数上盖。最后
$$
              \int K(s)/s\,d^2z\le C tK(t)
$$
由 $s\ge t$ 及 $2\alpha>1$ 逐二幂求和。因此 (6) 给所需的一致上盖。固定 $t>0$ 时，所有远尾可用同样的可积径向上盖。由此也可在 $i,j,k$ 上先积分光滑互离窗再按比例缩小，传递 (5)。这没有定义在同点上取平方的面磁随机变量。

## 对正测度的限制

若[次序稿 (3)](order.md#从两枚弱源得到一枚正测度)对 $X$ 成立，对其取三次项并用 (5)。左侧 $b$ 的三次项是 $-\partial_\lambda|_0 Q(e^\lambda i,e^\lambda j,e^\lambda k)$，合并时趋于 $-2rK'(r)$，用 (4) 之后的共同倍率导数。两边加 $4aK(r)$ 并除以 $2K(r)$ 得
$$
       -\frac{rK'(r)}{K(r)}-a
                            =\int H_X(r,t)\,\mu_X(dt).
$$
写 $\Delta_+=\mu_X(\{\infty\})$，为所有长距固定聚点的维数。因 $\mu_X$ 总质量为 $a$，
$$
   \boxed{\qquad
       -\frac{rK'(r)}{2K(r)}-\Delta_+
          =\frac12\int_{(0,\infty)}(1+H_X(r,t))\,\mu_X(dt) .
           \qquad}                                                  \tag{8}
$$
因而只要这条切线非固定，按[次序稿 (7)](order.md#两端的严格次序)及 (3)，其**每个有限距离的二点瞬时维数**均严格高于长距固定聚点的维数。并且对 $0<r\le R$ 和任意 $K_0\ge1$，
$$
 \begin{aligned}
    \lambda_X(R)-\Delta_+
       &\le C\left[K_0^{2\beta}(\lambda_X(r)-\Delta_+)
                              +a K_0^{-\eta}\right],\\
     \lambda_X(u)&=-uK'(u)/(2K(u)).
 \end{aligned}
$$
把 (8) 的积分在 $t=r/K_0$ 分开，其下用 (3) 的上盖，其上用同式的下盖即可。若一处达到 $\Delta_+$，整条切线已有尺度律。这些是正测度表示的后果，没有利用二点结论替代全律的选择。

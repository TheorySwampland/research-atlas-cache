# 逐层比较齐次场与非均匀场

固定有限零场铁磁 Ising 图。写 $P(h)=\log E e^{\sigma(h)}$，$m_i(h)=\partial_i P(h)$，$\Gamma_{ij}(h)=\partial_i\partial_j P(h)$，$\mathbf1$ 为全一窗。令
$$
     \pi_i(t)=\int_0^t m_i(s\mathbf1)\,ds,\qquad
     D(h)=\sum_i\pi_i(h_i)-P(h)\qquad(h_i\ge0).
$$
于是 $\sum_i\pi_i(t)=P(t\mathbf1)$。对 $0<p<2$ 置
$$
   E_p(h)=\int_0^\infty D(t h)\,\frac{dt}{t^{1+p}},\qquad
   K_p(i,j)=\int_0^\infty t^{1-p}\Gamma_{ij}(t\mathbf1)\,dt .
$$
$E_p$ 是[低阶谱扣除](surface.md)中体积扣除后、以 $p=2q$ 计阶的实轴积分，允许取到 $p=1$ 及以下。此时应直接对差积分。有限图上原点 $D(t h)=O_h(t^2)$，无穷远为 $O_h(1)$，因为两项有相同的线性系数 $\sum h_i$，且全正构型概率严格正。

## 两次按强度分层

对每一对 $i<j$ 记 $a=\min(h_i,h_j)$，$b=\max(h_i,h_j)$。下式以所标端点取各自 $a,b$，零长度项取零。
$$
  \boxed{\quad
    \sum_{i<j}\int_a^b(s-a)\Gamma_{ij}(s\mathbf1)\,ds
     \le D(h)\le
    \sum_{i<j}\int_a^b(b-s)\Gamma_{ij}(s\mathbf1)\,ds .
  \quad}                                                            \tag{1}
$$
沿截顶场 $h\wedge s$ 从零升高，导数是
$$
     \sum_{i:h_i>s}\big[m_i(s\mathbf1)-m_i(h\wedge s)\big] .
$$
每项用场段积分，GHS 给下盖 $\sum_{j:h_j<s}(s-h_j)\Gamma_{ij}(s\mathbf1)$。沿托底场 $h\vee s$ 从 $\max h$ 下降，初始 $D=0$，反向导数是
$$
     \sum_{i:h_i<s}\big[m_i(h\vee s)-m_i(s\mathbf1)\big] .
$$
由 GHS 上盖为 $\sum_{i:h_i<s< h_j}(h_j-s)\Gamma_{ij}(s\mathbf1)$，这里同时对 $i,j$ 求和。分段积分即得 (1)。特别 $D$ 非负，均匀场取零。两式只损失场值不同的站对，系数均为一。

对 $t h$ 应用 (1) 后，场积分变量换为 $ts$，用 Tonelli 得到
$$
  \boxed{\quad
  \sum_{i<j}K_p(i,j)\int_a^b (s-a)s^{p-2}ds
       \ \le E_p(h)\le\
  \sum_{i<j}K_p(i,j)\int_a^b (b-s)s^{p-2}ds .
  \quad}                                                            \tag{2}
$$
在 $p\le1$ 且 $a=0<b$ 时，上式右端相应积分允许无穷。$1<p<2$、$h=\mathbf1_A$ 时得到
$$
    \frac1p\sum_{i\in A,j\notin A}K_p(i,j)\le E_p(\mathbf1_A)
          \le\frac1{p(p-1)}\sum_{i\in A,j\notin A}K_p(i,j).         \tag{3}
$$
若 $1-\epsilon\le h_i\le1+\epsilon$，$\epsilon<1/2$，则对固定 $p$ 有
$$
    E_p(h)=(1+O_p(\epsilon))\,\frac12\sum_{i<j}
                              K_p(i,j)(h_i-h_j)^2.                  \tag{4}
$$
更精确地，两端的系数可直接用 $(1+\epsilon)^{p-2}$ 与 $(1-\epsilon)^{p-2}$。这控制任意维数、任意正实齐次背景下全体小相对扰动，位置和空间变化不限。

## 协方差单调给出的矩阵界

在严格正窗上定义
$$
           K_p^h(i,j)=\int_0^\infty t^{1-p}\Gamma_{ij}(t h)\,dt .
$$
$K_p^h$ 半正定，且当 $0<h\le k$ 时有
$$
          K_p^k\preceq K_p^h,\qquad K_p^k(i,j)\le K_p^h(i,j).
$$
前者由[实场模序 (1)](modulus.md)对任意有号虚向量在零处取二阶，后者由 GHS。把 $h$ 写为 $u^{1/p}$，$u>0$。函数 $\mathcal E_p(u)=E_p(u^{1/p})$ 对 $u$ 一次齐次，Hessian 的非对角元为 $-h_i^{1-p}h_j^{1-p}K_p^h(i,j)/p^2$。由齐次性 Hessian 消去 $u$，故
$$
  D^2\mathcal E_p(u)[u f,u f]
       =p^{-2}\sum_{i<j} h_i h_j K_p^h(i,j)(f_i-f_j)^2.           \tag{5}
$$
因此 $\mathcal E_p$ 凸。坐标趋零时用有限图一致的 $O(\min(t^2,1))$ 直接延拓。若图上有传递群，则 $\mathcal E_p$ 对其置换平均非增。对正窗把 $h$ 相差的比例控制在 $[a,b]$ 内，(5) 的边核 $h_i h_j K_p^h$ 可逐项比较到齐次场版本，因 $K_p^{s h}=s^{p-2}K_p^h$。与 (4) 相同，比例趋一时这份常数损失也趋零。

## 原格

在题定临界自由态，$\pi_i$ 均换成[体积稿](volume.md)的真实 $\pi$。对有限支撑 $h$，(1) 在自由耗尽时仍成立。对 $0<p<\gamma=3/(3-\alpha)$，$E_p(h)$ 有限，(2)、(3) 同样成立，$K_p$ 此时为无限格齐次协方差的积分。

为核对，取零场自由盒包含支撑，并把齐次实场置于整个自由盒。在任意固定 $t>0$，全格磁化和二点由自由耗尽取得，沿用 GKS。对 $i,j$ 固定，$K_p(i,j)$ 的大强度尾有一致指数上盖，小强度用 $|\Gamma_{ij}|\le1$ 即可。对整行，若 $t\ge\epsilon>0$，由[双流删除 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)有
$$
       \Gamma_{ij}(t\mathbf1)
          \le G_{ij}\cosh(t)^{-2(1+|i-j|_1)} .                    \tag{6}
$$
确实根分量至少含 $1+|i-j|_1$ 站，去掉接触它的所有键后以 GKS 比较，原配分比至少得到每个孤立站一个 $\cosh t$ 因子。对 $t\downarrow0$，在每个自由盒有
$$
 \int_0^\epsilon t^{1-p}\sum_j\Gamma_{ij}(t\mathbf1)\,dt
        =\int_0^\epsilon t^{1-p}\,d m_i(t\mathbf1)
                                 \lesssim\epsilon^{\gamma-p} .
$$
逐个二幂段用[体积项 (6)](volume.md)和自由盒磁化不超过全格即可。因此齐次核各行在耗尽中按绝对和收敛。(1) 的右端在 $a=0$ 时另含 $\int_0^b \Gamma_{ij}$，已由 $p=1$ 的整行收敛覆盖。原格的 $E_p$ 在零处由体积稿 (6) 控制，在无穷远由固定有限支撑逃逸到全正构型的线性系数相消控制。故 (1)–(3) 均可传递。对于任意固定有限支撑，$\mathcal E_p$ 的凸性也由有限盒极限得到。这里不对无限正背景直接求两项各自的总压强。

特别 $K_1$ 为对称转移概率，因为有限图
$$
                   \sum_j K_1(i,j)=m_i(\infty\mathbf1)-m_i(0)=1   \tag{7}
$$
且没有质量逃到无穷远。参见[端点稿](markov.md)的非均匀版本。这里还没有把同一核在不同距离的比较定标为一。
